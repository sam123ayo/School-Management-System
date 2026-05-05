# filepath: SProject/backend/routes/teacher.py
"""
Teacher API routes for School Management System.
Handles all teacher-related endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend import crud, schemas, models
from backend.routes.auth import get_current_user, require_role

# Create router instance
router = APIRouter(prefix="/teachers", tags=["Teachers"])


@router.post("/", response_model=schemas.TeacherResponse, status_code=status.HTTP_201_CREATED)
def create_teacher(teacher: schemas.TeacherCreate, 
                   current_user: models.User = Depends(require_role(["admin"])), 
                   db: Session = Depends(get_db)):
    """
    Create a new teacher.
    
    - **name**: Teacher's full name (required)
    - **subject**: Subject they teach (required)
    - **email**: Teacher's email (required, must be unique)
    """
    # Check if email already exists
    existing_teacher = crud.get_teacher_by_email(db, teacher.email)
    if existing_teacher:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    return crud.create_teacher(db, teacher)


@router.get("/", response_model=List[schemas.TeacherResponse], dependencies=[Depends(require_role(["admin", "teacher", "student"]))])
def read_teachers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Get all teachers with pagination.
    
    - **skip**: Number of records to skip (default: 0)
    - **limit**: Maximum number of records to return (default: 100)
    """
    teachers = crud.get_teachers(db, skip=skip, limit=limit)
    return teachers


@router.get("/{teacher_id}", response_model=schemas.TeacherResponse, dependencies=[Depends(require_role(["admin", "teacher", "student"]))])
def read_teacher(teacher_id: int, db: Session = Depends(get_db)):
    """
    Get a specific teacher by ID.
    
    - **teacher_id**: ID of the teacher to retrieve
    """
    teacher = crud.get_teacher(db, teacher_id)
    if teacher is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Teacher not found"
        )
    return teacher


@router.put("/{teacher_id}", response_model=schemas.TeacherResponse)
def update_teacher(teacher_id: int, teacher: schemas.TeacherUpdate, 
                   current_user: models.User = Depends(require_role(["admin"])), 
                   db: Session = Depends(get_db)):
    """
    Update an existing teacher.
    
    - **teacher_id**: ID of the teacher to update
    - All fields are optional - only provided fields will be updated
    """
    # Check if teacher exists
    db_teacher = crud.get_teacher(db, teacher_id)
    if db_teacher is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Teacher not found"
        )
    
    # Check if email is being changed and if it's already taken
    if teacher.email and teacher.email != db_teacher.email:
        existing = crud.get_teacher_by_email(db, teacher.email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
    
    return crud.update_teacher(db, teacher_id, teacher)


@router.delete("/{teacher_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_teacher(teacher_id: int, 
                   current_user: models.User = Depends(require_role(["admin"])), 
                   db: Session = Depends(get_db)):
    """
    Delete a teacher.
    
    - **teacher_id**: ID of the teacher to delete
    """
    success = crud.delete_teacher(db, teacher_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Teacher not found"
        )
    return None