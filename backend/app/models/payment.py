
import datetime
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    child_id = Column(Integer, ForeignKey("children.id"))
    amount = Column(Float, nullable=False)
    status = Column(String, nullable=False) # e.g., 'paid', 'pending', 'failed'
    method = Column(String) # e.g., 'card', 'cash', 'transfer'
    transaction_id = Column(String, unique=True, index=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationships
    child = relationship("Child")
