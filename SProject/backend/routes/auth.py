# filepath: SProject/backend/routes/auth.py

"""
Authentication API routes for School Management System.
Handles user login, registration, and JWT token generation.
"""

from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from sqlalchemy.orm import Session
from backend.database import get_db
from backend import crud, schemas, models

# ==================== ROUTER ====================
router = APIRouter(prefix="/auth", tags=["Authentication"])

# ==================== JWT CONFIG ====================
SECRET_KEY = "your-secret-key-change-in-production-12345678901234567890"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# ==================== OAUTH ====================
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

# ==================== TOKEN ====================
def create_access_token(data: dict, expires_delta: timedelta = None) -> str:
    to_encode = data.copy()

    expire = datetime.utcnow() + (
        expires_delta if expires_delta else timedelta(minutes=15)
    )

    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# ==================== CURRENT USER ====================
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        role: str = payload.get("role", "student")

        if username is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = None
    if role == "student":
        user = crud.get_student_by_email(db, username)
    elif role == "teacher":
        user = crud.get_teacher_by_email(db, username)
    else:
        user = crud.get_user_by_username(db, username)

    # Fallback to check users table just in case
    if user is None:
        user = crud.get_user_by_username(db, username)

    if user is None:
        raise credentials_exception

    # Attach required attributes for Pydantic UserResponse schema if missing
    if not hasattr(user, "username"):
        user.username = getattr(user, "email", username)
    if not hasattr(user, "is_active"):
        user.is_active = 1

    user.role = role
    return user

# ==================== ROLE CHECK ====================
def require_role(allowed_roles: list):
    def role_checker(current_user: models.User = Depends(get_current_user)):
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You don't have permission to perform this action"
            )
        return current_user
    return role_checker

# ==================== REGISTER ====================
@router.post("/register", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user.

    You can now create:
    - student
    - teacher
    - admin
    """

    # 🔐 VALID ROLES
    allowed_roles = ["admin", "teacher", "student"]

    # If role not provided → default to student
    if not user.role:
        user.role = "student"

    # Validate role
    if user.role not in allowed_roles:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid role. Must be one of {allowed_roles}"
        )

    # Check if username exists
    existing_user = crud.get_user_by_username(db, user.username)
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already registered"
        )

    # OPTIONAL (UNCOMMENT TO MAKE ADMIN-ONLY USER CREATION)
    # current_user = get_current_user()
    # if current_user.role != "admin":
    #     raise HTTPException(status_code=403, detail="Only admin can create users")

    return crud.create_user(db, user)

# ==================== LOGIN ====================
@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # 1. Check users table (Admin)
    user = crud.authenticate_user(db, form_data.username, form_data.password)
    role = None
    username = form_data.username

    if user:
        role = getattr(user, "role", "admin")
        username = getattr(user, "username", form_data.username)
    else:
        # 2. Check students table (fallback password "1234")
        student = crud.get_student_by_email(db, form_data.username)
        if student and form_data.password == "1234":
            role = "student"
            username = student.email
            user = student
        else:
            # 3. Check teachers table (fallback password "1234")
            teacher = crud.get_teacher_by_email(db, form_data.username)
            if teacher and form_data.password == "1234":
                role = "teacher"
                username = teacher.email
                user = teacher

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    access_token = create_access_token(
        data={
            "sub": username,
            "role": role   # 🔥 IMPORTANT
        },
        expires_delta=access_token_expires
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "role": role   # 🔥 SEND ROLE TO FRONTEND
    }

# ==================== CURRENT USER ====================
@router.get("/me", response_model=schemas.UserResponse)
def read_users_me(current_user: models.User = Depends(get_current_user)):
    return current_user