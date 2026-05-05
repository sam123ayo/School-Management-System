# filepath: SProject/backend/crud.py
"""
CRUD (Create, Read, Update, Delete) operations for all models.
Contains database manipulation functions.
"""

from sqlalchemy.orm import Session
import bcrypt
from typing import List, Optional
from . import models, schemas


# ==================== Password Utilities ====================

def hash_password(password: str) -> str:
    """Hash a plain text password."""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))


# ==================== Student CRUD ====================

def get_student(db: Session, student_id: int) -> Optional[models.Student]:
    """Get a student by ID."""
    return db.query(models.Student).filter(models.Student.id == student_id).first()


def get_students(db: Session, skip: int = 0, limit: int = 100) -> List[models.Student]:
    """Get all students with pagination."""
    return db.query(models.Student).offset(skip).limit(limit).all()


def get_student_by_email(db: Session, email: str) -> Optional[models.Student]:
    """Get a student by email."""
    return db.query(models.Student).filter(models.Student.email == email).first()


def create_student(db: Session, student: schemas.StudentCreate) -> models.Student:
    """Create a new student."""
    db_student = models.Student(
        name=student.name,
        age=student.age,
        class_name=student.class_name,
        email=student.email
    )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def update_student(db: Session, student_id: int, student: schemas.StudentUpdate) -> Optional[models.Student]:
    """Update an existing student."""
    db_student = get_student(db, student_id)
    if db_student:
        update_data = student.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_student, key, value)
        db.commit()
        db.refresh(db_student)
    return db_student


def delete_student(db: Session, student_id: int) -> bool:
    """Delete a student."""
    db_student = get_student(db, student_id)
    if db_student:
        db.delete(db_student)
        db.commit()
        return True
    return False


# ==================== Teacher CRUD ====================

def get_teacher(db: Session, teacher_id: int) -> Optional[models.Teacher]:
    """Get a teacher by ID."""
    return db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()


def get_teachers(db: Session, skip: int = 0, limit: int = 100) -> List[models.Teacher]:
    """Get all teachers with pagination."""
    return db.query(models.Teacher).offset(skip).limit(limit).all()


def get_teacher_by_email(db: Session, email: str) -> Optional[models.Teacher]:
    """Get a teacher by email."""
    return db.query(models.Teacher).filter(models.Teacher.email == email).first()


def create_teacher(db: Session, teacher: schemas.TeacherCreate) -> models.Teacher:
    """Create a new teacher."""
    db_teacher = models.Teacher(
        name=teacher.name,
        subject=teacher.subject,
        email=teacher.email
    )
    db.add(db_teacher)
    db.commit()
    db.refresh(db_teacher)
    return db_teacher


def update_teacher(db: Session, teacher_id: int, teacher: schemas.TeacherUpdate) -> Optional[models.Teacher]:
    """Update an existing teacher."""
    db_teacher = get_teacher(db, teacher_id)
    if db_teacher:
        update_data = teacher.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_teacher, key, value)
        db.commit()
        db.refresh(db_teacher)
    return db_teacher


def delete_teacher(db: Session, teacher_id: int) -> bool:
    """Delete a teacher."""
    db_teacher = get_teacher(db, teacher_id)
    if db_teacher:
        db.delete(db_teacher)
        db.commit()
        return True
    return False


# ==================== Course CRUD ====================

def get_course(db: Session, course_id: int) -> Optional[models.Course]:
    """Get a course by ID."""
    return db.query(models.Course).filter(models.Course.id == course_id).first()


def get_courses(db: Session, skip: int = 0, limit: int = 100) -> List[models.Course]:
    """Get all courses with pagination."""
    return db.query(models.Course).offset(skip).limit(limit).all()


def create_course(db: Session, course: schemas.CourseCreate) -> models.Course:
    """Create a new course."""
    db_course = models.Course(
        name=course.name,
        description=course.description,
        teacher_id=course.teacher_id
    )
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course


def update_course(db: Session, course_id: int, course: schemas.CourseUpdate) -> Optional[models.Course]:
    """Update an existing course."""
    db_course = get_course(db, course_id)
    if db_course:
        update_data = course.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_course, key, value)
        db.commit()
        db.refresh(db_course)
    return db_course


def delete_course(db: Session, course_id: int) -> bool:
    """Delete a course."""
    db_course = get_course(db, course_id)
    if db_course:
        db.delete(db_course)
        db.commit()
        return True
    return False


def enroll_student_in_course(db: Session, course_id: int, student_id: int) -> bool:
    """Enroll a student in a course."""
    course = get_course(db, course_id)
    student = get_student(db, student_id)
    if course and student:
        if student not in course.students:
            course.students.append(student)
            db.commit()
        return True
    return False


def unenroll_student_from_course(db: Session, course_id: int, student_id: int) -> bool:
    """Unenroll a student from a course."""
    course = get_course(db, course_id)
    student = get_student(db, student_id)
    if course and student:
        if student in course.students:
            course.students.remove(student)
            db.commit()
        return True
    return False


# ==================== User CRUD ====================

def get_user_by_username(db: Session, username: str) -> Optional[models.User]:
    """Get a user by username."""
    return db.query(models.User).filter(models.User.username == username).first()


def create_user(db: Session, user: schemas.UserCreate) -> models.User:
    """Create a new user."""
    hashed_password = hash_password(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password,
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def authenticate_user(db: Session, username: str, password: str) -> Optional[models.User]:
    """Authenticate a user by username and password."""
    user = get_user_by_username(db, username)
    if user and verify_password(password, user.hashed_password):
        return user
    return None


# ==================== Dashboard Stats ====================

def get_dashboard_stats(db: Session) -> dict:
    """Get dashboard statistics."""
    total_students = db.query(models.Student).count()
    total_teachers = db.query(models.Teacher).count()
    total_courses = db.query(models.Course).count()
    
    return {
        "total_students": total_students,
        "total_teachers": total_teachers,
        "total_courses": total_courses
    }