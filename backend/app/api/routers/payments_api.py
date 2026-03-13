
"""
SmartDMTT v4 — Payments router
Yangi funksiyalar qo'shildi:
- Webhook qabul qiluvchi: /webhook/{provider}
- Oylik qarzlar generatori: /generate-debts
"""
import logging
from datetime import date
from typing import Any, Dict
from fastapi import APIRouter, Depends, HTTPException, Query, Request

from app.api.deps import get_current_user
from app.models.user import User
from app.models.child import Child
from app.models.club import Club, Enrollment
from app.models.payment import Payment
from app.models.transaction import Transaction

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/payments", tags=["payments"])

# --------------------------------------------------------------------------
# Webhook qabul qiluvchi
# --------------------------------------------------------------------------

@router.post("/webhook/{provider}")
async def handle_webhook(provider: str, request: Request):
    """To'lov provayderlaridan (Click, Payme, etc.) webhook qabul qiladi."""
    try:
        payload = await request.json()
        logger.info(f"Webhook from {provider}: {payload}")
    except Exception as e:
        logger.error(f"Invalid webhook payload from {provider}: {e}")
        raise HTTPException(status_code=400, detail="Invalid JSON payload")

    # TODO: Har bir provayder uchun alohida `prepare` va `complete` logikasini implement qilish
    # Bu yerda biz umumiy Click strukturasiga asoslanamiz
    # 'service_id', 'click_trans_id', 'amount', 'action', 'error'

    # Click `prepare` request (to'lovni tasdiqlashdan oldin)
    if payload.get("action") == "0":
        return await handle_click_prepare(payload)

    # Click `complete` request (to'lov o'tgandan keyin)
    if payload.get("action") == "1":
        return await handle_click_complete(payload)

    return {"status": "ok"} # Boshqa holatlar uchun

async def handle_click_prepare(payload: Dict[str, Any]):
    """Click PREPARE so'rovini qayta ishlash"""
    payment_code = payload.get("merchant_trans_id") # Bizning tizimdagi `payment_code`
    if not payment_code:
        return {"error": -4, "error_note": "Transaction not found"}

    enrollment = await Enrollment.get_or_none(payment_id=payment_code)
    if not enrollment:
        return {"error": -5, "error_note": "User not found"}
        
    child = await Child.get(id=enrollment.child_id)
    club = await Club.get(id=enrollment.club_id)
    
    # Ma'lumotlar to'g'riligini tasdiqlash
    return {
        "click_trans_id": payload.get("click_trans_id"),
        "merchant_trans_id": payment_code,
        "merchant_prepare_id": enrollment.id,
        "error": 0,
        "error_note": "Success",
        "amount": club.price,
        "child_name": child.full_name,
        "club_name": club.name
    }


async def handle_click_complete(payload: Dict[str, Any]):
    """Click COMPLETE so'rovini qayta ishlash"""
    payment_code = payload.get("merchant_trans_id")
    
    # 1. Tranzaksiya allaqachon bajarilganmi?
    transaction = await Transaction.get_or_none(external_id=payload.get("click_trans_id"))
    if transaction:
        return {"error": -4, "error_note": "Already completed"}

    # 2. Xatolik bor-yo'qligini tekshirish
    if payload.get("error") != "0":
        return {"error": -9, "error_note": "Transaction cancelled"}

    # 3. Enrollmentni topish
    enrollment = await Enrollment.get_or_none(payment_id=payment_code)
    if not enrollment:
        return {"error": -5, "error_note": "User not found"}

    # 4. Yangi Transaction yozuvini yaratish
    new_transaction = await Transaction.create(
        external_id=payload.get("click_trans_id"),
        provider="click",
        amount=payload.get("amount"),
        status="completed",
        payload=payload
    )

    # 5. Yangi Payment yozuvini yaratish
    month_str = date.today().strftime("%Y-%m")
    payment, created = await Payment.get_or_create(
        enrollment_id=enrollment.id,
        month=month_str,
        defaults={
            "amount": payload.get("amount"),
            "status": "completed",
            "transaction_id": new_transaction.id
        }
    )
    if not created: # Agar qarz yozuvi oldinroq yaratilgan bo'lsa, uni yangilaymiz
        payment.status = "completed"
        payment.amount = payload.get("amount")
        payment.transaction_id = new_transaction.id
        await payment.save()

    return {
        "click_trans_id": payload.get("click_trans_id"),
        "merchant_trans_id": payment_code,
        "merchant_confirm_id": payment.id, # Bizning tizimdagi payment ID
        "error": 0,
        "error_note": "Success"
    }

# --------------------------------------------------------------------------
# Oylik qarzdorliklarni generatsiya qilish
# --------------------------------------------------------------------------
@router.post("/generate-debts")
async def generate_monthly_debts(current_user: User = Depends(get_current_user)):
    """Har oyning boshida barcha faol yozilishlar uchun 'pending' to'lovlarni yaratadi."""
    if current_user.role not in ("admin", "boshliq", "mmtb_boshligi"):
        raise HTTPException(status_code=403, detail="Ruxsat yo'q")

    month_str = date.today().strftime("%Y-%m")
    active_enrollments = await Enrollment.filter(status="active").all()
    
    created_count = 0
    for enr in active_enrollments:
        # Bu oy uchun to'lov mavjudligini tekshirish
        payment_exists = await Payment.filter(enrollment_id=enr.id, month=month_str).exists()
        if not payment_exists:
            club = await Club.get(id=enr.club_id)
            await Payment.create(
                enrollment_id=enr.id,
                amount=club.price,
                month=month_str,
                status="pending"
            )
            created_count += 1
            
    return {"ok": True, "message": f"{created_count} ta yangi qarz yozuvi yaratildi."}


# --------------------------------------------------------------------------
# Mavjud API (o'zgarishsiz)
# --------------------------------------------------------------------------

@router.get("/my-debts")
async def my_debts(current_user: User = Depends(get_current_user)):
    """Joriy oy to'lanmagan enrollmentlar (pending va yo'q bo'lganlar)"""
    month_str = date.today().strftime("%Y-%m")
    children  = await Child.filter(parent_id=current_user.id).all()
    result    = []

    for child in children:
        enrollments = await Enrollment.filter(child_id=child.id, status="active").all()
        for enr in enrollments:
            payment = await Payment.get_or_none(enrollment_id=enr.id, month=month_str)
            if payment and payment.status == "completed":
                continue
                
            club = await Club.get_or_none(id=enr.club_id)
            result.append({
                "enrollment_id": enr.id,
                "child_name":    child.full_name,
                "child_id":      child.id,
                "club_name":     club.name if club else "—",
                "club_id":       enr.club_id,
                "club_price":    float(club.price) if club else 0,
                "payment_id":    enr.payment_id,
                "month":         month_str,
                "is_paid":       False,
            })
    return result


@router.get("/my-history")
async def my_history(limit: int = Query(20, le=100), current_user: User = Depends(get_current_user)):
    children = await Child.filter(parent_id=current_user.id).all()
    child_ids = [c.id for c in children]
    if not child_ids: return []

    enr_ids = await Enrollment.filter(child_id__in=child_ids).values_list("id", flat=True)
    if not enr_ids: return []

    payments = await Payment.filter(enrollment_id__in=list(enr_ids), status="completed").order_by("-paid_at").limit(limit).all()

    result = []
    for p in payments:
        enr   = await Enrollment.get_or_none(id=p.enrollment_id)
        club  = await Club.get_or_none(id=enr.club_id) if enr else None
        child = await Child.get_or_none(id=enr.child_id) if enr else None
        result.append({
            "payment_id":  p.id,
            "month":       p.month,
            "amount":      float(p.amount) if p.amount else 0,
            "paid_at":     p.paid_at.isoformat() if p.paid_at else None,
            "club_name":   club.name  if club  else "—",
            "child_name":  child.full_name if child else "—",
        })
    return result

@router.get("/debtors")
async def debtors_list(kg_id: int = Query(None), current_user: User = Depends(get_current_user)):
    role = (current_user.role or "").lower()
    if role not in ("admin", "boshliq", "mmtb_boshligi", "director", "iqtisodchi"):
        raise HTTPException(403, "Ruxsat yo'q")

    month_str = date.today().strftime("%Y-%m")
    
    q_filter = {"status": "active"}
    if kg_id:
        q_filter["kindergarten_id"] = kg_id
    elif current_user.role == "director":
        q_filter["kindergarten_id"] = current_user.kindergarten_id
        
    children = await Child.filter(**q_filter)
    child_ids = [c.id for c in children]

    enrollments = await Enrollment.filter(child_id__in=child_ids, status="active")
    
    result = []
    for enr in enrollments:
        payment = await Payment.get_or_none(enrollment_id=enr.id, month=month_str)
        if payment and payment.status == 'completed':
            continue

        child  = await Child.get(id=enr.child_id)
        club   = await Club.get(id=enr.club_id)
        parent = await User.get_or_none(id=child.parent_id) if child else None
        result.append({
            "child_name":   child.full_name,
            "club_name":    club.name,
            "club_price":   float(club.price),
            "payment_id":   enr.payment_id,
            "parent_phone": parent.phone if parent else "—",
            "parent_name":  parent.full_name if parent else "—",
        })

    return {"month": month_str, "count": len(result), "debtors": result}

