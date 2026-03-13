
from sqlalchemy import Column, Integer, String, Enum, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, nullable=False) # 'parent', 'teacher', 'director'
    kindergarten_id = Column(Integer, ForeignKey("kindergartens.id"))

    # Relationships
    children = relationship("Child", back_populates="parent")
    kindergarten = relationship("Kindergarten", back_populates="users")
