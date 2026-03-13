
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import crud, models, schemas
from app.api import deps

router = APIRouter()


@router.post("/", response_model=schemas.Payment)
def create_payment(
    *, 
    db: Session = Depends(deps.get_db), 
    payment_in: schemas.PaymentCreate
) -> models.Payment:
    """
    Create new payment record.
    """
    payment = crud.payment.create_payment(db, payment=payment_in)
    return payment


@router.get("/{payment_id}", response_model=schemas.Payment)
def read_payment(
    *, 
    db: Session = Depends(deps.get_db), 
    payment_id: int
) -> models.Payment:
    """
    Get payment by ID.
    """
    payment = crud.payment.get_payment(db, payment_id=payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment


@router.get("/", response_model=List[schemas.Payment])
def read_payments(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
) -> List[models.Payment]:
    """
    Retrieve payment records.
    """
    payments = crud.payment.get_payments(db, skip=skip, limit=limit)
    return payments


@router.put("/{payment_id}", response_model=schemas.Payment)
def update_payment(
    *, 
    db: Session = Depends(deps.get_db), 
    payment_id: int, 
    payment_in: schemas.PaymentUpdate
) -> models.Payment:
    """
    Update payment.
    """
    payment = crud.payment.get_payment(db, payment_id=payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    payment = crud.payment.update_payment(db, payment_id=payment_id, payment=payment_in)
    return payment


@router.delete("/{payment_id}", response_model=schemas.Payment)
def delete_payment(
    *, 
    db: Session = Depends(deps.get_db), 
    payment_id: int
) -> models.Payment:
    """
    Delete a payment record.
    """
    payment = crud.payment.get_payment(db, payment_id=payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    payment = crud.payment.delete_payment(db, payment_id=payment_id)
    return payment
