
from sqlalchemy.orm import Session
from datetime import date

from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceCreate, AttendanceUpdate


def get_attendance(db: Session, attendance_id: int):
    return db.query(Attendance).filter(Attendance.id == attendance_id).first()


def get_attendance_by_child_and_date(db: Session, child_id: int, a_date: date):
    return db.query(Attendance).filter(Attendance.child_id == child_id, Attendance.date == a_date).first()


def get_attendances(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Attendance).offset(skip).limit(limit).all()


def create_attendance(db: Session, attendance: AttendanceCreate):
    db_attendance = Attendance(**attendance.dict())
    db.add(db_attendance)
    db.commit()
    db.refresh(db_attendance)
    return db_attendance


def update_attendance(db: Session, attendance_id: int, attendance: AttendanceUpdate):
    db_attendance = get_attendance(db, attendance_id)
    if db_attendance:
        update_data = attendance.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_attendance, key, value)
        db.add(db_attendance)
        db.commit()
        db.refresh(db_attendance)
    return db_attendance


def delete_attendance(db: Session, attendance_id: int):
    db_attendance = get_attendance(db, attendance_id)
    if db_attendance:
        db.delete(db_attendance)
        db.commit()
    return db_attendance
