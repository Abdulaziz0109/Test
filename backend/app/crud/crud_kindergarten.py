
from sqlalchemy.orm import Session

from app.models.kindergarten import Kindergarten
from app.schemas.kindergarten import KindergartenCreate, KindergartenUpdate


def get_kindergarten(db: Session, kindergarten_id: int):
    return db.query(Kindergarten).filter(Kindergarten.id == kindergarten_id).first()


def get_kindergartens(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Kindergarten).offset(skip).limit(limit).all()


def create_kindergarten(db: Session, kindergarten: KindergartenCreate):
    db_kindergarten = Kindergarten(**kindergarten.dict())
    db.add(db_kindergarten)
    db.commit()
    db.refresh(db_kindergarten)
    return db_kindergarten


def update_kindergarten(db: Session, kindergarten_id: int, kindergarten: KindergartenUpdate):
    db_kindergarten = get_kindergarten(db, kindergarten_id)
    if db_kindergarten:
        update_data = kindergarten.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_kindergarten, key, value)
        db.add(db_kindergarten)
        db.commit()
        db.refresh(db_kindergarten)
    return db_kindergarten


def delete_kindergarten(db: Session, kindergarten_id: int):
    db_kindergarten = get_kindergarten(db, kindergarten_id)
    if db_kindergarten:
        db.delete(db_kindergarten)
        db.commit()
    return db_kindergarten
