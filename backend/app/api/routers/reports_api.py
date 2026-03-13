
"""
SmartDMTT v4 — Hisobotlar va Analitika API

Bu router platforma faoliyati bo'yicha umumiy statistikani,
moliyaviy hisobotlarni va boshqa analitik ma'lumotlarni taqdim etadi.
"""
import logging
from datetime import date
from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from tortoise.functions import Count, Sum
from tortoise.query_utils import Q

from app.api.deps import get_current_user
from app.models.user import User
from app.models.child import Child
from app.models.kindergarten import Kindergarten, District
from app.models.club import Enrollment
from app.models.payment import Payment
from app.models.service_agreement import ServiceSubscription

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/reports", tags=["reports"])

# --------------------------------------------------------------------------
# Pydantic modellar
# --------------------------------------------------------------------------
class FinancialSummaryByKindergarten(BaseModel):
    kindergarten_id: int
    kindergarten_name: str
    total_revenue: float
    total_debt: float
    active_children: int

class FinancialSummaryByDistrict(BaseModel):
    district_id: int
    district_name: str
    total_revenue: float
    total_debt: float
    kindergartens_summary: List[FinancialSummaryByKindergarten]

# --------------------------------------------------------------------------
# Ruxsatlarni tekshirish
# --------------------------------------------------------------------------
def require_admin_or_boshliq(user: User):
    if user.role not in ("admin", "boshliq", "mmtb_boshligi"):
        raise HTTPException(status_code=403, detail="Ruxsat yo'q")

# ... (Mavjud dashboard endpoint'i o'zgarishsiz qoladi)

# --------------------------------------------------------------------------
# Hududlar bo'yicha moliyaviy hisobot
# --------------------------------------------------------------------------
@router.get("/financial-summary-by-region", response_model=List[FinancialSummaryByDistrict])
async def get_financial_summary_by_region(
    start_date: Optional[date] = Query(None, description="Boshlanish sanasi (YYYY-MM-DD)"),
    end_date: Optional[date] = Query(None, description="Tugash sanasi (YYYY-MM-DD)"),
    current_user: User = Depends(get_current_user)
):
    """Tumanlar va bog'chalar kesimida moliyaviy hisobot (tushum va qarzdorlik)."""
    require_admin_or_boshliq(current_user)

    # Sanalar bo'yicha filtr
    date_filter = Q()
    if start_date:
        date_filter &= Q(month__gte=start_date.strftime("%Y-%m"))
    if end_date:
        date_filter &= Q(month__lte=end_date.strftime("%Y-%m"))

    # Barcha tumanlarni olish
    districts = await District.all()
    response = []

    for district in districts:
        kindergartens_in_district = await Kindergarten.filter(district_id=district.id)
        kg_summaries = []
        district_revenue = 0
        district_debt = 0

        for kg in kindergartens_in_district:
            # Bog'chadagi bolalar ID'larini yig'ish
            child_ids = await Child.filter(kindergarten_id=kg.id).values_list("id", flat=True)
            if not child_ids: continue

            # Enrollment ID'larni topish
            enrollment_ids = await Enrollment.filter(child_id__in=child_ids).values_list("id", flat=True)

            # Tushum va qarzdorlikni hisoblash (faqat to'garaklar uchun)
            payments = await Payment.filter(date_filter, enrollment_id__in=enrollment_ids)
            
            kg_revenue = sum(p.amount for p in payments if p.status == "completed")
            kg_debt = sum(p.amount for p in payments if p.status == "pending")
            
            kg_summaries.append(FinancialSummaryByKindergarten(
                kindergarten_id=kg.id,
                kindergarten_name=kg.name,
                total_revenue=float(kg_revenue),
                total_debt=float(kg_debt),
                active_children=len(child_ids)
            ))
            district_revenue += kg_revenue
            district_debt += kg_debt
        
        if kg_summaries: # Faqat ma'lumoti bor tumanlarni qo'shish
            response.append(FinancialSummaryByDistrict(
                district_id=district.id,
                district_name=district.name,
                total_revenue=float(district_revenue),
                total_debt=float(district_debt),
                kindergartens_summary=kg_summaries
            ))
    
    return response

