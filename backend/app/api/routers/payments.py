
"""
SmartDMTT v4.2 — To'lovlar API Router (Cleaned)

- Yagona /webhook/{provider} endpointi.
- Eski Click/Paynet endpointlari olib tashlandi.
- Fon rejimida ishlaydigan to'lovlarni qayta ishlash logikasi.
"""
import logging
from typing import Any, Dict

from fastapi import APIRouter, HTTPException, Request, BackgroundTasks

from app.models.transaction import Transaction
from app.services.payment_processor import process_payment
# Olib tashlangan Pydantic modellar va boshqa eski importlar keraksiz

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/payments", tags=["Payments"])


@router.post("/webhook/{provider}", status_code=200)
async def payment_webhook(provider: str, request: Request, background_tasks: BackgroundTasks):
    """
    Yagona webhook endpointi barcha to'lov tizimlari uchun.
    """
    try:
        payload = await request.json()
    except Exception:
        # Agar JSON xato bo'lsa ham, providerdan kelgan so'rovni saqlab qolishga harakat qilamiz
        raw_body = await request.body()
        payload = {"raw_payload": raw_body.decode('utf-8', errors='ignore')}
        logger.warning(f"Invalid JSON from {provider}, saving raw body.")

    # 1. Tranzaksiyani darhol log qilish
    transaction = await Transaction.create(
        provider=provider.lower(),
        payload=payload,
        status="received"
    )

    # 2. To'lovni fon rejimida qayta ishlash
    background_tasks.add_task(process_payment, transaction_id=transaction.id)

    # Ayrim to'lov tizimlari muvaffaqiyatli javob kutadi.
    # Ularga mos javobni bu yerda shakllantirish mumkin.
    # Hozircha umumiy javob qaytaramiz.
    return {"status": "received", "transaction_id": str(transaction.id)}


# --- To'lov tarixi va statusini tekshirish kabi boshqa endpointlar --- #
# Bu qism keyinchalik yangi modellarga moslab qayta yozilishi mumkin.
# Masalan, `payment_history` endi `Payment` va `Transaction` jadvallarini 
# birgalikda ishlatib, to'liqroq ma'lumot berishi mumkin.

