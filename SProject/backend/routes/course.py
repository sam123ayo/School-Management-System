# filepath: SProject/backend/routes/course.py
"""
Course API routes for School Management System.
Handles all course-related endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.database import get_db
from backend import crud, schemas, models
from backend.routes.auth import get_current_user, require_role

# Create router instance
router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("/", response_model=schemas.CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(course: schemas.CourseCreate, 
                  current_user: models.User = Depends(require_role(["admin", "teacher"])), 
                  db: Session = Depends(get_db)):
    """
    Create a new course.
    
    - **name**: Course name (required)
    - **description**: Course description (optional)
    - **teacher_id**: ID of the teacher assigned to this course (optional)
    """
    # Check if teacher exists if provided
    if course.teacher_id:
        teacher = crud.get_teacher(db, course.teacher_id)
        if not teacher:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Teacher not found"
            )
    
    return crud.create_course(db, course)


@router.get("/", response_model=List[schemas.CourseResponse], dependencies=[Depends(require_role(["admin", "teacher", "student"]))])
def read_courses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Get all courses with pagination.
    
    - **skip**: Number of records to skip (default: 0)
    - **limit**: Maximum number of records to return (default: 100)
    """
    courses = crud.get_courses(db, skip=skip, limit=limit)
    return courses


@router.get("/{course_id}", response_model=schemas.CourseResponse, dependencies=[Depends(require_role(["admin", "teacher", "student"]))])
def read_course(course_id: int, db: Session = Depends(get_db)):
    """
    Get a specific course by ID.
    
    - **course_id**: ID of the course to retrieve
    """
    course = crud.get_course(db, course_id)
    if course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    return course


@router.put("/{course_id}", response_model=schemas.CourseResponse)
def update_course(course_id: int, course: schemas.CourseUpdate, 
                  current_user: models.User = Depends(require_role(["admin", "teacher"])), 
                  db: Session = Depends(get_db)):
    """
    Update an existing course.
    
    - **course_id**: ID of the course to update
    - All fields are optional - only provided fields will be updated
    """
    # Check if course exists
    db_course = crud.get_course(db, course_id)
    if db_course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    # Check if teacher exists if being changed
    if course.teacher_id:
        teacher = crud.get_teacher(db, course.teacher_id)
        if not teacher:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Teacher not found"
            )
    
    return crud.update_course(db, course_id, course)


@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course(course_id: int, 
                  current_user: models.User = Depends(require_role(["admin"])), 
                  db: Session = Depends(get_db)):
    """
    Delete a course.
    
    - **course_id**: ID of the course to delete
    """
    success = crud.delete_course(db, course_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    return None


@router.post("/{course_id}/assign/{teacher_id}", status_code=status.HTTP_200_OK, dependencies=[Depends(require_role(["admin"]))])
def assign_teacher(course_id: int, teacher_id: int, db: Session = Depends(get_db)):
    """
    Assign a teacher to a course.
    
    - **course_id**: ID of the course
    - **teacher_id**: ID of the teacher to assign
    """
    course = crud.get_course(db, course_id)
    teacher = crud.get_teacher(db, teacher_id)
    
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    if not teacher:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Teacher not found"
        )
    
    course.teacher_id = teacher_id
    db.commit()
    db.refresh(course)
    
    return {"message": "Teacher assigned successfully"}


@router.get("/{course_id}/students", response_model=List[schemas.StudentResponse], dependencies=[Depends(require_role(["admin", "teacher", "student"]))])
def get_course_students(course_id: int, db: Session = Depends(get_db)):
    """
    Get all students enrolled in a course.
    
    - **course_id**: ID of the course
    """
    course = crud.get_course(db, course_id)
    if course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    return course.students