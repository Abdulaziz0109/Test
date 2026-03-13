
from sqlalchemy import Column, Integer, String, Date, ForeignKey, Enum
from sqlalchemy.orm import relationship

from app.db.base_class import Base

class Child(Base):
    __tablename__ = "children"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True, nullable=False)
    birth_date = Column(Date, nullable=False)
    kindergarten_id = Column(Integer, ForeignKey("kindergartens.id"))
    parent_id = Column(Integer, ForeignKey("users.id"))
    group = Column(String) # Maybe ForeignKey to a 'groups' table in the future
    status = Column(String, default="active")

    # Relationships
    parent = relationship("User", back_populates="children")
    kindergarten = relationship("Kindergarten", back_populates="children")
