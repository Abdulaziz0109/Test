
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import crud, models, schemas
from app.api import deps

router = APIRouter()


@router.post("/", response_model=schemas.Club)
def create_club(
    *, 
    db: Session = Depends(deps.get_db), 
    club_in: schemas.ClubCreate
) -> models.Club:
    """
    Create new club.
    """
    club = crud.club.create_club(db, club=club_in)
    return club


@router.get("/{club_id}", response_model=schemas.Club)
def read_club(
    *, 
    db: Session = Depends(deps.get_db), 
    club_id: int
) -> models.Club:
    """
    Get club by ID.
    """
    club = crud.club.get_club(db, club_id=club_id)
    if not club:
        raise HTTPException(status_code=404, detail="Club not found")
    return club


@router.get("/", response_model=List[schemas.Club])
def read_clubs(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
) -> List[models.Club]:
    """
    Retrieve clubs.
    """
    clubs = crud.club.get_clubs(db, skip=skip, limit=limit)
    return clubs


@router.put("/{club_id}", response_model=schemas.Club)
def update_club(
    *, 
    db: Session = Depends(deps.get_db), 
    club_id: int, 
    club_in: schemas.ClubUpdate
) -> models.Club:
    """
    Update club.
    """
    club = crud.club.get_club(db, club_id=club_id)
    if not club:
        raise HTTPException(status_code=404, detail="Club not found")
    club = crud.club.update_club(db, club_id=club_id, club=club_in)
    return club


@router.delete("/{club_id}", response_model=schemas.Club)
def delete_club(
    *, 
    db: Session = Depends(deps.get_db), 
    club_id: int
) -> models.Club:
    """
    Delete a club.
    """
    club = crud.club.get_club(db, club_id=club_id)
    if not club:
        raise HTTPException(status_code=404, detail="Club not found")
    club = crud.club.delete_club(db, club_id=club_id)
    return club
