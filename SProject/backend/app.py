# filepath: SProject/backend/app.py
"""
Main FastAPI application for School Management System.
Entry point for the backend API.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import init_db, SessionLocal
from .routes import student, teacher, course, auth
from . import models

app = FastAPI(
    title="School Management System API",
    description="A RESTful API for managing students, teachers, courses, and enrollments",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS (only once)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080", "http://127.0.0.1:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router)
app.include_router(student.router)
app.include_router(teacher.router)
app.include_router(course.router)


@app.on_event("startup")
async def startup_event():
    init_db()


@app.get("/")
def read_root():
    return {
        "message": "Welcome to School Management System API",
        "version": "1.0.0"
    }


@app.get("/dashboard")
def get_dashboard():
    from sqlalchemy.orm import Session

    db: Session = SessionLocal()
    try:
        return {
            "total_students": db.query(models.Student).count(),
            "total_teachers": db.query(models.Teacher).count(),
            "total_courses": db.query(models.Course).count()
        }
    finally:
        db.close()