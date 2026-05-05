# filepath: SProject/backend/schemas.py
"""
Pydantic schemas for request/response validation.
Defines data models for API endpoints.
"""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List


# ==================== Student Schemas ====================

class StudentBase(BaseModel):
    """Base schema for Student with common fields."""
    name: str = Field(..., min_length=1, max_length=100)
    age: int = Field(..., ge=1, le=150)
    class_name: str = Field(..., min_length=1, max_length=50)
    email: EmailStr


class StudentCreate(StudentBase):
    """Schema for creating a new student."""
    pass


class StudentUpdate(BaseModel):
    """Schema for updating an existing student."""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    age: Optional[int] = Field(None, ge=1, le=150)
    class_name: Optional[str] = Field(None, min_length=1, max_length=50)
    email: Optional[EmailStr] = None


class StudentResponse(StudentBase):
    """Schema for student response."""
    id: int

    class Config:
        from_attributes = True


class StudentWithCourses(StudentResponse):
    """Schema for student with enrolled courses."""
    courses: List["CourseResponse"] = []

    class Config:
        from_attributes = True


# ==================== Teacher Schemas ====================

class TeacherBase(BaseModel):
    """Base schema for Teacher with common fields."""
    name: str = Field(..., min_length=1, max_length=100)
    subject: str = Field(..., min_length=1, max_length=100)
    email: EmailStr


class TeacherCreate(TeacherBase):
    """Schema for creating a new teacher."""
    pass


class TeacherUpdate(BaseModel):
    """Schema for updating an existing teacher."""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    subject: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None


class TeacherResponse(TeacherBase):
    """Schema for teacher response."""
    id: int

    class Config:
        from_attributes = True


class TeacherWithCourses(TeacherResponse):
    """Schema for teacher with their courses."""
    courses: List["CourseResponse"] = []

    class Config:
        from_attributes = True


# ==================== Course Schemas ====================

class CourseBase(BaseModel):
    """Base schema for Course with common fields."""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)


class CourseCreate(CourseBase):
    """Schema for creating a new course."""
    teacher_id: Optional[int] = None


class CourseUpdate(BaseModel):
    """Schema for updating an existing course."""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    teacher_id: Optional[int] = None


class CourseResponse(CourseBase):
    """Schema for course response."""
    id: int
    teacher_id: Optional[int] = None

    class Config:
        from_attributes = True


class CourseWithDetails(CourseResponse):
    """Schema for course with teacher and student details."""
    teacher: Optional[TeacherResponse] = None
    students: List[StudentResponse] = []

    class Config:
        from_attributes = True


# ==================== Auth Schemas ====================

class UserCreate(BaseModel):
    """Schema for creating a new user."""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6)
    role: str = Field(default="student")  # admin, teacher, student


class UserLogin(BaseModel):
    """Schema for user login."""
    username: str
    password: str


class Token(BaseModel):
    """Schema for JWT token response."""
    access_token: str
    token_type: str = "bearer"
    role: Optional[str] = None


class TokenData(BaseModel):
    """Schema for token data."""
    username: Optional[str] = None


# ==================== Dashboard Schema ====================

class DashboardStats(BaseModel):
    """Schema for dashboard statistics."""
    total_students: int
    total_teachers: int
    total_courses: int


# ==================== User Response Schema ====================

class UserResponse(BaseModel):
    """Schema for user response."""
    id: int
    username: str
    email: str
    role: str
    is_active: int

    class Config:
        from_attributes = True