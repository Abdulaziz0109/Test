
"""
SmartDMTT - District model for territorial division.
"""
from tortoise import fields
from tortoise.models import Model

class District(Model):
    """Represents a district within a region."""
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=100, description="Name of the district (e.g., 'Chilonzor tumani')")
    
    # Foreign Key to Region
    region = fields.ForeignKeyField(
        "models.Region", 
        related_name="districts", 
        description="The region this district belongs to"
    )
    
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "districts"
        unique_together = ("name", "region") # A district name should be unique within a region

    def __str__(self):
        return self.name
