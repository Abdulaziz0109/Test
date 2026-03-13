
from pydantic import BaseModel
from typing import Optional, List
from .user import User
from .child import Child

# Shared properties
class KindergartenBase(BaseModel):
    name: str
    address: Optional[str] = None

# Properties to receive on item creation
class KindergartenCreate(KindergartenBase):
    pass

# Properties to receive on item update
class KindergartenUpdate(KindergartenBase):
    pass

# Properties shared by models stored in DB
class KindergartenInDBBase(KindergartenBase):
    id: int
    
    class Config:
        from_attributes = True

# Properties to return to client
class Kindergarten(KindergartenInDBBase):
    # To show related users and children when fetching a kindergarten
    users: List[User] = []
    children: List[Child] = []

# Properties stored in DB
class KindergartenInDB(KindergartenInDBBase):
    pass
