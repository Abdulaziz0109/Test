
"""
SmartDMTT - Transaction model

Logs every payment attempt received from external payment gateways like Click, Payme, etc.
This table is crucial for auditing and ensuring no payment is lost.
"""
from tortoise import fields
from tortoise.models import Model

class Transaction(Model):
    """Represents a single financial transaction attempt from a payment provider."""
    id = fields.UUIDField(pk=True)
    
    # The unique identifier from the payment provider (e.g., Click's transaction_id)
    external_id = fields.CharField(max_length=255, index=True)
    
    # The payment provider's name (e.g., 'click', 'payme')
    provider = fields.CharField(max_length=50, index=True)
    
    # The amount of money in the transaction
    amount = fields.DecimalField(max_digits=12, decimal_places=2)
    
    # The status of the transaction from the provider's perspective
    status = fields.CharField(max_length=50)
    
    # The raw data payload received from the webhook. Essential for debugging.
    payload = fields.JSONField(null=True)
    
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "transactions"

    def __str__(self):
        return f"Transaction {self.external_id} via {self.provider}"
