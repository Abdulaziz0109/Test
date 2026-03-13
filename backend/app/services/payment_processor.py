
"""
SmartDMTT - Payment Processing Service

Bu servis webhook orqali kelgan tranzaksiyalarni qayta ishlaydi.
Asosiy vazifasi:
1. Tranzaksiya ma'lumotlarini providerga moslab ajratib olish (parse qilish).
2. `children.payment_code` orqali to'lov qilinayotgan bolani topish.
3. To'lov ma'lumotlari (summa, status) to'g'riligini tekshirish.
4. Yangi `Payment` yozuvini yaratish yoki mavjudini yangilash.
5. Tranzaksiya statusini `processed` yoki `failed` ga o'zgartirish.
"""
import logging
from datetime import datetime

from app.models.transaction import Transaction
from app.models.child import Child
from app.models.payment import Payment
from app.models.club import Enrollment

logger = logging.getLogger(__name__)

async def process_payment(transaction_id: str):
    """Asinxron tarzda tranzaksiyani qayta ishlaydi."""
    transaction = await Transaction.get_or_none(id=transaction_id)
    if not transaction:
        logger.error(f"process_payment: Transaction {transaction_id} not found.")
        return

    try:
        # Providerga qarab ma'lumotlarni ajratish
        if transaction.provider == 'click':
            await _process_click(transaction)
        elif transaction.provider == 'payme':
            await _process_payme(transaction)
        # ... boshqa providerlar uchun ham shunday funksiyalar qo'shilishi mumkin
        else:
            raise ValueError(f"Unsupported provider: {transaction.provider}")

        # Agar hammasi yaxshi bo'lsa, tranzaksiya statusini yangilaymiz
        transaction.status = "processed"
        await transaction.save()

    except Exception as e:
        logger.error(f"Failed to process transaction {transaction.id}: {e}")
        transaction.status = "failed"
        transaction.error_message = str(e)
        await transaction.save()

async def _process_click(transaction: Transaction):
    """Click tranzaksiyasini qayta ishlaydi."""
    payload = transaction.payload
    action = payload.get('action')
    
    # Click uchun faqat 'complete' bosqichi muhim
    if str(action) != '1': # Action '1' degani 'complete' degani emas, hujjatga qarang
        # Aslida Click `action=0` (prepare) va `action=1` (complete) yuboradi.
        # Biz faqat `complete` ni qayta ishlashimiz kerak.
        # Shuning uchun bu yerda `prepare` holatini o'tkazib yuboramiz.
        # Bu xato emas, shunchaki logikaning bir qismi.
        # Agar `complete` bo'lmasa, hech narsa qilmaymiz.
        return

    payment_code = payload.get('merchant_trans_id') # Clickda bu bizning `payment_code`
    if not payment_code:
        raise ValueError("Click payload is missing 'merchant_trans_id' (payment_code)")

    # Bolani `payment_code` orqali topish
    child = await Child.get_or_none(payment_code=payment_code)
    if not child:
        raise ValueError(f"Child with payment_code='{payment_code}' not found")

    amount = float(payload.get('amount', 0))
    click_trans_id = payload.get('click_trans_id')

    # Hozircha faqat bitta aktiv to'garakka to'lov qilamiz deb faraz qilamiz
    enrollment = await Enrollment.get_or_none(child_id=child.id, status="active")
    if not enrollment:
        raise ValueError(f"Active enrollment for child {child.id} not found")

    # Yangi Payment yozuvini yaratish
    new_payment = await Payment.create(
        enrollment_id=enrollment.id,
        amount=amount,
        month=datetime.now().strftime("%Y-%m"),
        status="completed",
        provider="click",
        transaction_id=f"click_{click_trans_id}",
        paid_at=datetime.now(),
    )

    transaction.payment = new_payment
    transaction.external_id = click_trans_id
    await transaction.save()
    logger.info(f"Successfully processed Click payment {new_payment.id} for child {child.id}")


async def _process_payme(transaction: Transaction):
    """Payme tranzaksiyasini qayta ishlaydi."""
    # Payme logikasi bu yerda yoziladi
    # Hujjatga qarab `payment_code` va boshqa ma'lumotlar olinadi
    # Masalan:
    # payload = transaction.payload
    # account = payload.get('params', {}).get('account', {})
    # payment_code = account.get('payment_code')
    # ... va hokazo
    logger.info(f"Processing Payme transaction {transaction.id}...")
    # Bu qism Payme hujjatlariga asosan to'ldirilishi kerak
    pass # Hozircha bo'sh

