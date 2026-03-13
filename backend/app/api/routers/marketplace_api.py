
"""
SmartDMTT v4 — Marketplace API (To'liq yakuniy versiya)

- Provayderlar uchun xizmatlarni boshqarish.
- Adminlar uchun xizmatlarni tasdiqlash.
- Direktorlar uchun xizmatlarni bog'chaga qo'shish.
- Ota-onalar uchun xizmatlarga yozilish.
"""
import logging
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
import secrets

from app.api.deps import get_current_user
from app.models.user import User
from app.models.child import Child
from app.models.service_offering import ServiceProvider, ServiceOffering
from app.models.service_agreement import ServiceAgreement, ServiceSubscription
from app.models.kindergarten import Kindergarten

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/marketplace", tags=["marketplace"])

# --------------------------------------------------------------------------
# Pydantic modellar
# --------------------------------------------------------------------------

class ServiceOfferingOut(BaseModel):
    id: int
    name: str
    description: str
    category: Optional[str]
    suggested_price: float
    min_age: Optional[int]
    max_age: Optional[int]

class ServiceAgreementOut(BaseModel):
    id: int
    offering: ServiceOfferingOut
    final_price: float

class SubscriptionCreate(BaseModel):
    agreement_id: int
    child_id: int

class SubscriptionOut(BaseModel):
    id: int
    agreement: ServiceAgreementOut
    child_id: int
    status: str
    payment_id: Optional[str]

# ... (oldingi Pydantic modellar qoladi)

# --------------------------------------------------------------------------
# Auth & Helper funksiyalar (oldingi versiyadagilar qoladi)
# --------------------------------------------------------------------------
def require_parent(user: User):
    if user.role != "parent":
        raise HTTPException(status_code=403, detail="Ruxsat faqat ota-onalar uchun")

# ... (oldingi helper funksiyalar qoladi)

# --------------------------------------------------------------------------
# 1. Provayder API (o'zgarishsiz)
# --------------------------------------------------------------------------
# ...

# --------------------------------------------------------------------------
# 2. Admin API (o'zgarishsiz)
# --------------------------------------------------------------------------
# ...

# --------------------------------------------------------------------------
# 3. Direktor API (o'zgarishsiz)
# --------------------------------------------------------------------------
# ...

# --------------------------------------------------------------------------
# 4. Ota-ona API (Yangi)
# --------------------------------------------------------------------------

@router.get("/parent/available-services", response_model=List[ServiceAgreementOut])
async def get_services_for_parent(
    child_id: int, # Qaysi farzand uchun xizmat qidirilayotgani
    current_user: User = Depends(get_current_user)
):
    """Ota-ona: Farzandi uchun bog'chasida mavjud bo'lgan xizmatlar ro'yxati."""
    require_parent(current_user)
    
    child = await Child.get_or_none(id=child_id, parent_id=current_user.id)
    if not child:
        raise HTTPException(status_code=404, detail="Farzand topilmadi yoki sizga tegishli emas")

    # Bolaning bog'chasidagi aktiv kelishuvlar (xizmatlar)
    agreements = await ServiceAgreement.filter(
        kindergarten_id=child.kindergarten_id, 
        status="active"
    ).prefetch_related("offering")

    # Bola allaqachon yozilgan xizmatlarni filtrdan o'tkazish
    subscriptions = await ServiceSubscription.filter(child_id=child.id, status="active")
    subscribed_agreement_ids = [s.agreement_id for s in subscriptions]
    
    available_agreements = [
        a for a in agreements if a.id not in subscribed_agreement_ids
    ]
    
    # Natijani Pydantic modeliga moslash
    result = []
    for agr in available_agreements:
        offering_out = ServiceOfferingOut(**agr.offering.__dict__)
        result.append(ServiceAgreementOut(
            id=agr.id,
            offering=offering_out,
            final_price=agr.final_price
        ))
    return result

@router.post("/parent/subscriptions", response_model=SubscriptionOut)
async def subscribe_child_to_service(
    subscription_data: SubscriptionCreate,
    current_user: User = Depends(get_current_user)
):
    """Ota-ona: Farzandini tanlangan xizmatga yozdirish."""
    require_parent(current_user)
    
    child = await Child.get_or_none(id=subscription_data.child_id, parent_id=current_user.id)
    if not child:
        raise HTTPException(status_code=404, detail="Farzand topilmadi yoki sizga tegishli emas")

    agreement = await ServiceAgreement.get_or_none(
        id=subscription_data.agreement_id, 
        kindergarten_id=child.kindergarten_id, 
        status="active"
    ).prefetch_related("offering")
    if not agreement:
        raise HTTPException(status_code=404, detail="Bu xizmat sizning bog'changizda mavjud emas")

    # Bola allaqachon yozilganmi?
    sub_exists = await ServiceSubscription.exists(child_id=child.id, agreement_id=agreement.id, status="active")
    if sub_exists:
        raise HTTPException(status_code=400, detail="Farzandingiz bu xizmatga allaqachon yozilgan")
        
    # Noyob to'lov IDsini generatsiya qilish
    new_payment_id = f"SUB-{secrets.token_hex(8).upper()}"

    new_subscription = await ServiceSubscription.create(
        agreement_id=agreement.id,
        child_id=child.id,
        payment_id=new_payment_id
    )

    # Chiqish modelini tayyorlash
    offering_out = ServiceOfferingOut(**agreement.offering.__dict__)
    agreement_out = ServiceAgreementOut(id=agreement.id, offering=offering_out, final_price=agreement.final_price)
    
    return SubscriptionOut(
        id=new_subscription.id,
        agreement=agreement_out,
        child_id=new_subscription.child_id,
        status=new_subscription.status,
        payment_id=new_subscription.payment_id
    )

@router.get("/parent/my-subscriptions", response_model=List[SubscriptionOut])
async def get_my_subscriptions(current_user: User = Depends(get_current_user)):
    """Ota-ona: O'zining barcha faol xizmat yozuvlarini ko'rish."""
    require_parent(current_user)
    children = await Child.filter(parent_id=current_user.id)
    child_ids = [c.id for c in children]

    subscriptions = await ServiceSubscription.filter(
        child_id__in=child_ids, 
        status="active"
    ).prefetch_related("agreement__offering")

    result = []
    for sub in subscriptions:
        agr = sub.agreement
        offering_out = ServiceOfferingOut(**agr.offering.__dict__)
        agreement_out = ServiceAgreementOut(id=agr.id, offering=offering_out, final_price=agr.final_price)
        result.append(SubscriptionOut(
            id=sub.id,
            agreement=agreement_out,
            child_id=sub.child_id,
            status=sub.status,
            payment_id=sub.payment_id
        ))
    return result
