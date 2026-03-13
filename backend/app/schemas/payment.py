
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# Shared properties
class PaymentBase(BaseModel):
    child_id: int
    amount: float
    status: str
    method: Optional[str] = None
    transaction_id: Optional[str] = None

# Properties to receive on item creation
class PaymentCreate(PaymentBase):
    pass

# Properties to receive on item update
class PaymentUpdate(BaseModel):
    status: Optional[str] = None
    method: Optional[str] = None
    transaction_id: Optional[str] = None

# Properties shared by models stored in DB
class PaymentInDBBase(PaymentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Properties to return to client
class Payment(PaymentInDBBase):
    pass

# Properties stored in DB
class PaymentInDB(PaymentInDBBase):
    pass
