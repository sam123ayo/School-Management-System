# filepath: SProject/backend/models.py
"""
SQLAlchemy database models for School Management System.
Defines database tables and relationships.
"""

from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from .database import Base


# Association table for many-to-many relationship between students and courses
enrollments = Table(
    'enrollments',
    Base.metadata,
    Column('student_id', Integer, ForeignKey('students.id'), primary_key=True),
    Column('course_id', Integer, ForeignKey('courses.id'), primary_key=True)
)


class Student(Base):
    """
    Student model representing students in the school.
    """
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    class_name = Column(String(50), nullable=False)  # class is a reserved word
    email = Column(String(100), unique=True, nullable=False, index=True)

    # Relationship with courses (many-to-many)
    courses = relationship("Course", secondary=enrollments, back_populates="students")


class Teacher(Base):
    """
    Teacher model representing teachers in the school.
    """
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    subject = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False, index=True)

    # Relationship with courses (one-to-many)
    courses = relationship("Course", back_populates="teacher")


class Course(Base):
    """
    Course model representing courses offered by the school.
    """
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(String(500))
    teacher_id = Column(Integer, ForeignKey("teachers.id"), nullable=True)

    # Relationships
    teacher = relationship("Teacher", back_populates="courses")
    students = relationship("Student", secondary=enrollments, back_populates="courses")


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    email = Column(String, unique=True)
    hashed_password = Column(String)
    role = Column(String, default="student")  # 👈 IMPORTANT