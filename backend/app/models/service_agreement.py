
"""
SmartDMTT v4 — Marketplace modullari (2-qism)
ServiceAgreement: Bog'cha va xizmat taklifi o'rtasidagi kelishuv.
ServiceSubscription: Bolani tasdiqlangan xizmatga yozish.
"""
from tortoise import fields
from tortoise.models import Model

class ServiceAgreement(Model):
    """Bog'cha va Service Offering o'rtasidagi kelishuv.
    Direktor xizmatni tasdiqlaganda yaratiladi.
    """
    id = fields.IntField(pk=True)
    
    kindergarten = fields.ForeignKeyField("models.Kindergarten", related_name="service_agreements")
    offering = fields.ForeignKeyField("models.ServiceOffering", related_name="agreements")
    
    # Bog'cha uchun belgilangan yakuniy narx
    final_price = fields.DecimalField(max_digits=12, decimal_places=0)
    
    # Platforma komissiyasi (foizda)
    platform_fee_percent = fields.DecimalField(max_digits=5, decimal_places=2, default=10.00)
    
    # Bog'chaning ulushi (foizda)
    kindergarten_fee_percent = fields.DecimalField(max_digits=5, decimal_places=2, default=5.00)
    
    status = fields.CharField(
        max_length=20, 
        default="active", 
        description="active | suspended | terminated"
    )
    
    created_at = fields.DatetimeField(auto_now_add=True)
    
    class Meta:
        table = "service_agreements"
        unique_together = ("kindergarten", "offering") # Bitta bog'cha bitta xizmatni bir marta qo'shishi mumkin


class ServiceSubscription(Model):
    """Bolani ma'lum bir xizmatga (ServiceAgreement orqali) yozish.
    Bu `Enrollment` modelining marketplace uchun analogi.
    """
    id = fields.IntField(pk=True)
    
    # Qaysi kelishuvga (qaysi bog'chadagi qaysi xizmatga) yozilayotgani
    agreement = fields.ForeignKeyField("models.ServiceAgreement", related_name="subscriptions")
    
    child = fields.ForeignKeyField("models.Child", related_name="service_subscriptions")
    
    status = fields.CharField(
        max_length=15, 
        default="active", 
        description="active | paused | cancelled"
    )

    # To'lovlar uchun unikal ID (Click, Payme uchun)
    payment_id = fields.CharField(max_length=50, unique=True, null=True) 

    start_date = fields.DateField(auto_now_add=True)
    end_date = fields.DateField(null=True)

    class Meta:
        table = "service_subscriptions"
