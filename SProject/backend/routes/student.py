# filepath: SProject/backend/routes/student.py
"""
Student API routes for School Management System.
Handles all student-related endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend import crud, schemas, models
from backend.routes.auth import get_current_user, require_role

# Create router instance
router = APIRouter(prefix="/students", tags=["Students"])


@router.post("/", response_model=schemas.StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: schemas.StudentCreate, 
                   current_user: models.User = Depends(require_role(["admin", "teacher", "student"])), 
                   db: Session = Depends(get_db)):
    """
    Create a new student.
    
    - **name**: Student's full name (required)
    - **age**: Student's age (required, must be 1-150)
    - **class_name**: Class/grade (required)
    - **email**: Student's email (required, must be unique)
    """
    # Check if email already exists
    existing_student = crud.get_student_by_email(db, student.email)
    if existing_student:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    return crud.create_student(db, student)


@router.get("/", response_model=List[schemas.StudentResponse])
def read_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Get all students with pagination.
    
    - **skip**: Number of records to skip (default: 0)
    - **limit**: Maximum number of records to return (default: 100)
    """
    students = crud.get_students(db, skip=skip, limit=limit)
    return students


@router.get("/{student_id}", response_model=schemas.StudentResponse)
def read_student(student_id: int, db: Session = Depends(get_db)):
    """
    Get a specific student by ID.
    
    - **student_id**: ID of the student to retrieve
    """
    student = crud.get_student(db, student_id)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    return student


@router.put("/{student_id}", response_model=schemas.StudentResponse)
def update_student(student_id: int, student: schemas.StudentUpdate, 
                   current_user: models.User = Depends(require_role(["admin", "teacher"])), 
                   db: Session = Depends(get_db)):
    """
    Update an existing student.
    
    - **student_id**: ID of the student to update
    - All fields are optional - only provided fields will be updated
    """
    # Check if student exists
    db_student = crud.get_student(db, student_id)
    if db_student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    
    # Check if email is being changed and if it's already taken
    if student.email and student.email != db_student.email:
        existing = crud.get_student_by_email(db, student.email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
    
    return crud.update_student(db, student_id, student)


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, 
                   current_user: models.User = Depends(require_role(["admin"])), 
                   db: Session = Depends(get_db)):
    """
    Delete a student.
    
    - **student_id**: ID of the student to delete
    """
    success = crud.delete_student(db, student_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    return None


@router.post("/{student_id}/enroll/{course_id}", status_code=status.HTTP_200_OK)
def enroll_student(student_id: int, course_id: int,
                   current_user: models.User = Depends(require_role(["admin", "teacher"])), 
                   db: Session = Depends(get_db)):
    """
    Enroll a student in a course.
    
    - **student_id**: ID of the student
    - **course_id**: ID of the course
    """
    success = crud.enroll_student_in_course(db, course_id, student_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student or Course not found"
        )
    return {"message": "Student enrolled successfully"}


@router.delete("/{student_id}/enroll/{course_id}", status_code=status.HTTP_200_OK)
def unenroll_student(student_id: int, course_id: int,
                     current_user: models.User = Depends(require_role(["admin", "teacher"])), 
                     db: Session = Depends(get_db)):
    """
    Unenroll a student from a course.
    
    - **student_id**: ID of the student
    - **course_id**: ID of the course
    """
    success = crud.unenroll_student_from_course(db, course_id, student_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student or Course not found"
        )
    return {"message": "Student unenrolled successfully"}