
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import date

from app import crud, models, schemas
from app.api import deps

router = APIRouter()


@router.post("/", response_model=schemas.Attendance)
def create_attendance(
    *, 
    db: Session = Depends(deps.get_db), 
    attendance_in: schemas.AttendanceCreate
) -> models.Attendance:
    """
    Create new attendance record.
    """
    # Optional: Check if a record for this child and date already exists
    existing_attendance = crud.attendance.get_attendance_by_child_and_date(db, child_id=attendance_in.child_id, a_date=attendance_in.date)
    if existing_attendance:
        raise HTTPException(status_code=400, detail="Attendance for this child on this date already exists.")
    attendance = crud.attendance.create_attendance(db, attendance=attendance_in)
    return attendance


@router.get("/{attendance_id}", response_model=schemas.Attendance)
def read_attendance(
    *, 
    db: Session = Depends(deps.get_db), 
    attendance_id: int
) -> models.Attendance:
    """
    Get attendance by ID.
    """
    attendance = crud.attendance.get_attendance(db, attendance_id=attendance_id)
    if not attendance:
        raise HTTPException(status_code=404, detail="Attendance not found")
    return attendance


@router.get("/", response_model=List[schemas.Attendance])
def read_attendances(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
) -> List[models.Attendance]:
    """
    Retrieve attendance records.
    """
    attendances = crud.attendance.get_attendances(db, skip=skip, limit=limit)
    return attendances


@router.put("/{attendance_id}", response_model=schemas.Attendance)
def update_attendance(
    *, 
    db: Session = Depends(deps.get_db), 
    attendance_id: int, 
    attendance_in: schemas.AttendanceUpdate
) -> models.Attendance:
    """
    Update attendance.
    """
    attendance = crud.attendance.get_attendance(db, attendance_id=attendance_id)
    if not attendance:
        raise HTTPException(status_code=404, detail="Attendance not found")
    attendance = crud.attendance.update_attendance(db, attendance_id=attendance_id, attendance=attendance_in)
    return attendance


@router.delete("/{attendance_id}", response_model=schemas.Attendance)
def delete_attendance(
    *, 
    db: Session = Depends(deps.get_db), 
    attendance_id: int
) -> models.Attendance:
    """
    Delete an attendance record.
    """
    attendance = crud.attendance.get_attendance(db, attendance_id=attendance_id)
    if not attendance:
        raise HTTPException(status_code=404, detail="Attendance not found")
    attendance = crud.attendance.delete_attendance(db, attendance_id=attendance_id)
    return attendance
