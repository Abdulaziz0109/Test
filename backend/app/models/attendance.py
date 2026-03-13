
from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    child_id = Column(Integer, ForeignKey("children.id"))
    date = Column(Date, nullable=False)
    status = Column(String, nullable=False) # e.g., 'present', 'absent', 'sick'
    teacher_id = Column(Integer, ForeignKey("users.id")) # Who marked the attendance

    # Relationships
    child = relationship("Child")
    teacher = relationship("User")
