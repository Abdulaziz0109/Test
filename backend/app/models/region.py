
"""
SmartDMTT - Region model for territorial division.
"""
from tortoise import fields
from tortoise.models import Model

class Region(Model):
    """Represents a geographical region, like a state or province."""
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=100, unique=True, description="Name of the region (e.g., 'Toshkent viloyati')")
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "regions"

    def __str__(self):
        return self.name
