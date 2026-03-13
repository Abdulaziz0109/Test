
from sqlalchemy.orm import Session

from app.models.club import Club
from app.schemas.club import ClubCreate, ClubUpdate


def get_club(db: Session, club_id: int):
    return db.query(Club).filter(Club.id == club_id).first()


def get_clubs(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Club).offset(skip).limit(limit).all()


def create_club(db: Session, club: ClubCreate):
    db_club = Club(**club.dict())
    db.add(db_club)
    db.commit()
    db.refresh(db_club)
    return db_club


def update_club(db: Session, club_id: int, club: ClubUpdate):
    db_club = get_club(db, club_id)
    if db_club:
        update_data = club.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_club, key, value)
        db.add(db_club)
        db.commit()
        db.refresh(db_club)
    return db_club


def delete_club(db: Session, club_id: int):
    db_club = get_club(db, club_id)
    if db_club:
        db.delete(db_club)
        db.commit()
    return db_club
