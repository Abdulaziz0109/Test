
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Club(Base):
    __tablename__ = "clubs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    teacher_id = Column(Integer, ForeignKey("users.id"))
    price = Column(Float)
    capacity = Column(Integer)
    kindergarten_id = Column(Integer, ForeignKey("kindergartens.id"))

    # Relationships
    teacher = relationship("User")
    kindergarten = relationship("Kindergarten", back_populates="clubs")
