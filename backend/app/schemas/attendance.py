
from pydantic import BaseModel
from datetime import date
from typing import Optional

# Shared properties
class AttendanceBase(BaseModel):
    child_id: int
    date: date
    status: str
    teacher_id: int

# Properties to receive on item creation
class AttendanceCreate(AttendanceBase):
    pass

# Properties to receive on item update
class AttendanceUpdate(BaseModel):
    status: Optional[str] = None

# Properties shared by models stored in DB
class AttendanceInDBBase(AttendanceBase):
    id: int

    class Config:
        from_attributes = True

# Properties to return to client
class Attendance(AttendanceInDBBase):
    pass

# Properties stored in DB
class AttendanceInDB(AttendanceInDBBase):
    pass
