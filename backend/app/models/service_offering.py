
"""
SmartDMTT v4 — Marketplace modullari
ServiceOffering: Tashqi provayderlar tomonidan taklif qilinadigan xizmatlar katalogi.
"""
from tortoise import fields
from tortoise.models import Model

class ServiceProvider(Model):
    """Tashqi xizmat ko'rsatuvchi kompaniya yoki yakka tartibdagi tadbirkor."""
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=150)
    
    # Providerning platformadagi user accounti
    user = fields.ForeignKeyField("models.User", related_name="provider_profile", null=True)
    
    description = fields.TextField(null=True)
    contact_person = fields.CharField(max_length=100, null=True)
    phone = fields.CharField(max_length=20, null=True)
    email = fields.CharField(max_length=100, null=True)
    
    # Bank rekvizitlari va boshqa yuridik ma'lumotlar
    legal_info = fields.JSONField(null=True)
    
    is_active = fields.BooleanField(default=True)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "service_providers"

class ServiceOffering(Model):
    """Provayder tomonidan yaratilgan va marketplacega qo'yilgan xizmat taklifi."""
    id = fields.IntField(pk=True)
    
    # Xizmat egasi bo'lgan provayder
    provider = fields.ForeignKeyField("models.ServiceProvider", related_name="offerings")
    
    name = fields.CharField(max_length=200)
    description = fields.TextField()
    category = fields.CharField(max_length=50, null=True, description="Sport, Art, Education, IT")
    
    # Provayder tomonidan tavsiya etilgan narx
    suggested_price = fields.DecimalField(max_digits=12, decimal_places=0)
    
    # Xizmat haqida qo'shimcha ma'lumotlar
    min_age = fields.IntField(null=True)
    max_age = fields.IntField(null=True)
    duration_minutes = fields.IntField(null=True, description="Bitta dars davomiyligi")
    lessons_per_month = fields.IntField(null=True, description="Bir oydagi darslar soni")
    
    status = fields.CharField(
        max_length=20, 
        default="pending_review", 
        description="pending_review | approved | rejected"
    )
    
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "service_offerings"

