
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Kindergarten(Base):
    __tablename__ = "kindergartens"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    address = Column(String)
    
    # Relationships
    users = relationship("User", back_populates="kindergarten")
    children = relationship("Child", back_populates="kindergarten")
    clubs = relationship("Club", back_populates="kindergarten")
