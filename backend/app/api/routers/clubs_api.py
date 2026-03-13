"""
SmartDMTT v4 — Clubs router (to'liq)
CRUD (Create, Read, Update, Delete) funksiyalari qo'shildi
"""
import logging
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from app.api.deps import get_current_user
from app.models.user import User
from app.models.child import Child
from app.models.club import Club, Enrollment
from app.models.payment import Payment

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/clubs", tags=["clubs"])

# --------------------------------------------------------------------------
# Pydantic modellar
# --------------------------------------------------------------------------

class ClubBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    capacity: int = 20
    teacher_id: Optional[int] = None
    schedule_days: Optional[List[str]] = []
    schedule_time: Optional[str] = None
    age_min: Optional[int] = None
    age_max: Optional[int] = None
    is_active: bool = True

class ClubCreate(ClubBase):
    kindergarten_id: Optional[int] = None

class ClubUpdate(ClubBase):
    name: Optional[str] = None
    price: Optional[float] = None
    capacity: Optional[int] = None

class ClubOut(ClubBase):
    id: int
    kindergarten_id: int
    current_enrollment: int = 0


# Helper funksiya
def has_permission(user: User):
    return user.role in ("admin", "director", "boshliq", "mmtb_boshligi")

# --------------------------------------------------------------------------
# To'garak CRUD
# --------------------------------------------------------------------------

@router.post("", response_model=ClubOut)
async def create_club(club_data: ClubCreate, current_user: User = Depends(get_current_user)):
    """Yangi to'garak yaratish. Faqat direktor va admin uchun."""
    if not has_permission(current_user):
        raise HTTPException(status_code=403, detail="Ruxsat yo'q")

    if current_user.role == "director" and not current_user.kindergarten_id:
        raise HTTPException(status_code=400, detail="Siz bog'chaga biriktirilmagansiz")

    kindergarten_id = club_data.kindergarten_id if current_user.role == "admin" else current_user.kindergarten_id

    if not kindergarten_id:
        raise HTTPException(status_code=400, detail="Bog'cha ID'si ko'rsatilmagan")

    new_club = await Club.create(
        **club_data.dict(exclude_unset=True),
        kindergarten_id=kindergarten_id
    )
    return ClubOut(
        **new_club.__dict__,
        kindergarten_id=new_club.kindergarten_id,
        current_enrollment=0
    )


@router.get("/{club_id}", response_model=ClubOut)
async def get_club(club_id: int, current_user: User = Depends(get_current_user)):
    """Bitta to'garak ma'lumotlarini olish."""
    club = await Club.get_or_none(id=club_id)
    if not club:
        raise HTTPException(status_code=404, detail="To'garak topilmadi")

    enrollment_count = await Enrollment.filter(club_id=club.id, status="active").count()

    return ClubOut(
        **club.__dict__,
        kindergarten_id=club.kindergarten_id,
        current_enrollment=enrollment_count
    )


@router.put("/{club_id}", response_model=ClubOut)
async def update_club(club_id: int, club_data: ClubUpdate, current_user: User = Depends(get_current_user)):
    """To'garak ma'lumotlarini yangilash."""
    if not has_permission(current_user):
        raise HTTPException(status_code=403, detail="Ruxsat yo'q")

    club = await Club.get_or_none(id=club_id)
    if not club:
        raise HTTPException(status_code=404, detail="To'garak topilmadi")

    if current_user.role == "director" and club.kindergarten_id != current_user.kindergarten_id:
        raise HTTPException(status_code=403, detail="Siz faqat o'z bog'changizdagi to'garakni o'zgartira olasiz")

    update_data = club_data.dict(exclude_unset=True)
    await club.update_from_dict(update_data).save()

    enrollment_count = await Enrollment.filter(club_id=club.id, status="active").count()

    return ClubOut(
        **club.__dict__,
        kindergarten_id=club.kindergarten_id,
        current_enrollment=enrollment_count
    )


@router.delete("/{club_id}")
async def delete_club(club_id: int, current_user: User = Depends(get_current_user)):
    """To'garakni o'chirish (statusini `is_active=False` qilish)."""
    if not has_permission(current_user):
        raise HTTPException(status_code=403, detail="Ruxsat yo'q")

    club = await Club.get_or_none(id=club_id)
    if not club:
        raise HTTPException(status_code=404, detail="To'garak topilmadi")

    if current_user.role == "director" and club.kindergarten_id != current_user.kindergarten_id:
        raise HTTPException(status_code=403, detail="Ruxsat yo'q")

    club.is_active = False
    await club.save()
    return {"ok": True, "message": "To'garak muvaffaqiyatli yopildi"}


# --------------------------------------------------------------------------
# Mavjud funksiyalar (o'zgarishsiz)
# --------------------------------------------------------------------------

@router.get("", response_model=List[ClubOut])
async def list_clubs(
    kg_id: Optional[int] = Query(None),
    current_user: User = Depends(get_current_user),
):
    """Barcha to'garaklarni ro'yxatini olish.
    Direktor uchun faqat o'z bog'chasiniki, admin uchun barcha yoki tanlangani.
    """
    if current_user.role == 'director':
        q = Club.filter(kindergarten_id=current_user.kindergarten_id)
    elif kg_id:
        q = Club.filter(kindergarten_id=kg_id)
    else:
        q = Club.all()
    
    clubs = await q.order_by("name").all()
    result = []
    for c in clubs:
        count = await Enrollment.filter(club_id=c.id, status="active").count()
        result.append(ClubOut(
            id=c.id,
            name=c.name,
            description=c.description,
            price=float(c.price or 0),
            capacity=c.capacity,
            teacher_id=c.teacher_id,
            schedule_days=c.schedule_days,
            schedule_time=c.schedule_time,
            age_min=c.age_min,
            age_max=c.age_max,
            is_active=c.is_active,
            kindergarten_id=c.kindergarten_id,
            current_enrollment=count
        ))
    return result


class EnrollBody(BaseModel):
    club_id:  int
    child_id: int

@router.post("/enroll")
async def enroll(body: EnrollBody, current_user: User = Depends(get_current_user)):
    child = await Child.get_or_none(id=body.child_id)
    if not child:
        raise HTTPException(404, "Bola topilmadi")
    if current_user.role == "parent" and child.parent_id != current_user.id:
        raise HTTPException(403, "Bu farzand sizga tegishli emas")

    club = await Club.get_or_none(id=body.club_id)
    if not club:
        raise HTTPException(404, "To'garak topilmadi")
    if not club.is_active:
        raise HTTPException(400, "Bu to'garak faol emas")

    existing = await Enrollment.get_or_none(club_id=body.club_id, child_id=body.child_id, status="active")
    if existing:
        raise HTTPException(400, "Bu bola allaqachon bu to'garakka yozilgan")

    count = await Enrollment.filter(club_id=club.id, status="active").count()
    if club.capacity and count >= club.capacity:
        raise HTTPException(400, "To'garakda bo'sh o'rin yo'q.")

    enr = await Enrollment.create(
        club_id=body.club_id,
        child_id=body.child_id,
        status="active"
    )
    return {"ok": True, "enrollment_id": enr.id}


@router.delete("/enrollments/{enrollment_id}")
async def unenroll(enrollment_id: int, current_user: User = Depends(get_current_user)):
    """Yozilishdan chiqarish. Admin/Direktor uchun."""
    if not has_permission(current_user):
        raise HTTPException(403, "Ruxsat yo'q")

    enr = await Enrollment.get_or_none(id=enrollment_id)
    if not enr:
        raise HTTPException(404, "Yozilish topilmadi")
        
    if current_user.role == "director":
        child = await Child.get(id=enr.child_id)
        if child.kindergarten_id != current_user.kindergarten_id:
            raise HTTPException(403, "Siz faqat o'z bog'changizdagi bolani o'chira olasiz")

    enr.status = "cancelled"
    await enr.save()
    return {"ok": True}
