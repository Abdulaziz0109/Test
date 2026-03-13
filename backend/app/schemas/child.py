
from pydantic import BaseModel
from datetime import date
from typing import Optional

# Shared properties
class ChildBase(BaseModel):
    full_name: str
    birth_date: date
    group: Optional[str] = None
    status: Optional[str] = "active"
    kindergarten_id: int
    parent_id: int

# Properties to receive on item creation
class ChildCreate(ChildBase):
    pass

# Properties to receive on item update
class ChildUpdate(ChildBase):
    pass

# Properties shared by models stored in DB
class ChildInDBBase(ChildBase):
    id: int

    class Config:
        from_attributes = True

# Properties to return to client
class Child(ChildInDBBase):
    pass

# Properties stored in DB
class ChildInDB(ChildInDBBase):
    pass
