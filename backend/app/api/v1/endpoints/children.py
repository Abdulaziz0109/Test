
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import crud, models, schemas
from app.api import deps

router = APIRouter()


@router.post("/", response_model=schemas.Child)
def create_child(
    *, 
    db: Session = Depends(deps.get_db), 
    child_in: schemas.ChildCreate
) -> models.Child:
    """
    Create new child.
    """
    child = crud.child.create_child(db, child=child_in)
    return child


@router.get("/{child_id}", response_model=schemas.Child)
def read_child(
    *, 
    db: Session = Depends(deps.get_db), 
    child_id: int
) -> models.Child:
    """
    Get child by ID.
    """
    child = crud.child.get_child(db, child_id=child_id)
    if not child:
        raise HTTPException(status_code=404, detail="Child not found")
    return child


@router.get("/", response_model=List[schemas.Child])
def read_children(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
) -> List[models.Child]:
    """
    Retrieve children.
    """
    children = crud.child.get_children(db, skip=skip, limit=limit)
    return children


@router.put("/{child_id}", response_model=schemas.Child)
def update_child(
    *, 
    db: Session = Depends(deps.get_db), 
    child_id: int, 
    child_in: schemas.ChildUpdate
) -> models.Child:
    """
    Update child.
    """
    child = crud.child.get_child(db, child_id=child_id)
    if not child:
        raise HTTPException(status_code=404, detail="Child not found")
    child = crud.child.update_child(db, child_id=child_id, child=child_in)
    return child


@router.delete("/{child_id}", response_model=schemas.Child)
def delete_child(
    *, 
    db: Session = Depends(deps.get_db), 
    child_id: int
) -> models.Child:
    """
    Delete a child.
    """
    child = crud.child.get_child(db, child_id=child_id)
    if not child:
        raise HTTPException(status_code=404, detail="Child not found")
    child = crud.child.delete_child(db, child_id=child_id)
    return child
