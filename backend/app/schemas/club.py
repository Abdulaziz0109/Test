
from pydantic import BaseModel
from typing import Optional

# Shared properties
class ClubBase(BaseModel):
    name: str
    price: Optional[float] = None
    capacity: Optional[int] = None
    teacher_id: int
    kindergarten_id: int

# Properties to receive on item creation
class ClubCreate(ClubBase):
    pass

# Properties to receive on item update
class ClubUpdate(ClubBase):
    pass

# Properties shared by models stored in DB
class ClubInDBBase(ClubBase):
    id: int

    class Config:
        from_attributes = True

# Properties to return to client
class Club(ClubInDBBase):
    pass

# Properties stored in DB
class ClubInDB(ClubInDBBase):
    pass
