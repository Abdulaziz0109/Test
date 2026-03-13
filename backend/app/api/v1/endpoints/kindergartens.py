
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import crud, models, schemas
from app.api import deps

router = APIRouter()


@router.post("/", response_model=schemas.Kindergarten)
def create_kindergarten(
    *, 
    db: Session = Depends(deps.get_db), 
    kindergarten_in: schemas.KindergartenCreate
) -> models.Kindergarten:
    """
    Create new kindergarten.
    """
    kindergarten = crud.kindergarten.create_kindergarten(db, kindergarten=kindergarten_in)
    return kindergarten


@router.get("/{kindergarten_id}", response_model=schemas.Kindergarten)
def read_kindergarten(
    *, 
    db: Session = Depends(deps.get_db), 
    kindergarten_id: int
) -> models.Kindergarten:
    """
    Get kindergarten by ID.
    """
    kindergarten = crud.kindergarten.get_kindergarten(db, kindergarten_id=kindergarten_id)
    if not kindergarten:
        raise HTTPException(status_code=404, detail="Kindergarten not found")
    return kindergarten


@router.get("/", response_model=List[schemas.Kindergarten])
def read_kindergartens(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
) -> List[models.Kindergarten]:
    """
    Retrieve kindergartens.
    """
    kindergartens = crud.kindergarten.get_kindergartens(db, skip=skip, limit=limit)
    return kindergartens


@router.put("/{kindergarten_id}", response_model=schemas.Kindergarten)
def update_kindergarten(
    *, 
    db: Session = Depends(deps.get_db), 
    kindergarten_id: int, 
    kindergarten_in: schemas.KindergartenUpdate
) -> models.Kindergarten:
    """
    Update kindergarten.
    """
    kindergarten = crud.kindergarten.get_kindergarten(db, kindergarten_id=kindergarten_id)
    if not kindergarten:
        raise HTTPException(status_code=404, detail="Kindergarten not found")
    kindergarten = crud.kindergarten.update_kindergarten(db, kindergarten_id=kindergarten_id, kindergarten=kindergarten_in)
    return kindergarten


@router.delete("/{kindergarten_id}", response_model=schemas.Kindergarten)
def delete_kindergarten(
    *, 
    db: Session = Depends(deps.get_db), 
    kindergarten_id: int
) -> models.Kindergarten:
    """
    Delete a kindergarten.
    """
    kindergarten = crud.kindergarten.get_kindergarten(db, kindergarten_id=kindergarten_id)
    if not kindergarten:
        raise HTTPException(status_code=404, detail="Kindergarten not found")
    kindergarten = crud.kindergarten.delete_kindergarten(db, kindergarten_id=kindergarten_id)
    return kindergarten
