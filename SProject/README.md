# School Management System

A full-stack web application for managing school operations including students, teachers, courses, and enrollments.

## 📋 Features

- **Authentication System**: Secure JWT-based login with password hashing
- **Student Management**: Add, edit, delete, and view student records
- **Teacher Management**: Add, edit, delete, and view teacher records
- **Course Management**: Create courses, assign teachers, and enroll students
- **Dashboard**: Overview of total students, teachers, and courses

## 🛠️ Tech Stack

- **Frontend**: HTML, CSS, JavaScript (Vanilla)
- **Backend**: Python with FastAPI
- **Database**: MySQL with SQLAlchemy ORM
- **Authentication**: JWT (JSON Web Tokens)

## 📁 Project Structure

```
SProject/
├── backend/
│   ├── app.py              # Main FastAPI application
│   ├── database.py         # Database configuration
│   ├── models.py           # SQLAlchemy models
│   ├── schemas.py          # Pydantic schemas
│   ├── crud.py             # CRUD operations
│   ├── requirements.txt    # Python dependencies
│   └── routes/
│       ├── auth.py         # Authentication routes
│       ├── student.py      # Student routes
│       ├── teacher.py      # Teacher routes
│       └── course.py       # Course routes
│
├── frontend/
│   ├── index.html          # Landing page
│   ├── login.html          # Login page
│   ├── dashboard.html      # Dashboard
│   ├── students.html       # Student management
│   ├── teachers.html       # Teacher management
│   ├── courses.html        # Course management
│   ├── css/
│   │   └── styles.css      # Stylesheet
│   └── js/
│       ├── api.js          # API functions
│       └── app.js          # Application logic
│
├── database/
│   └── schema.sql          # MySQL database schema
│
└── README.md               # This file
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8 or higher
- MySQL Server 5.7 or higher
- Node.js (optional, for development)

### Step 1: Database Setup

1. Install MySQL Server if not already installed
2. Start MySQL service
3. Create the database by running the schema:

```bash
# Login to MySQL
mysql -u root -p

# Run the schema (from project root)
SOURCE database/schema.sql;
```

Or import the schema file directly:
```bash
mysql -u root -p < database/schema.sql
```

### Step 2: Backend Setup

1. Navigate to the backend directory:
```bash
cd SProject/backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Update database configuration in `database.py`:
```python
DATABASE_URL = "mysql+pymysql://username:password@localhost:3306/school_db"
```

Replace `username` and `password` with your MySQL credentials.

6. Start the FastAPI server:
```bash
uvicorn app:app --reload
```

The API will be available at: `http://localhost:8000`

API Documentation (Swagger UI): `http://localhost:8000/docs`

### Step 3: Frontend Setup

1. Navigate to the frontend directory:
```bash
cd SProject/frontend
```

2. Start a local web server (optional but recommended):

Using Python:
```bash
python -m http.server 8080
```

Using Node.js (http-server):
```bash
npx http-server -p 8080
```

3. Open your browser and navigate to:
- Landing page: `http://localhost:8080/index.html`
- Login: `http://localhost:8080/login.html`

### Default Login Credentials

- **Username**: `admin`
- **Password**: `admin123`

> ⚠️ **Security Note**: Change the default password in production!

## 📡 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/login` | Login and get JWT token |
| POST | `/auth/register` | Register a new user |
| GET | `/auth/me` | Get current user info |

### Students
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/students/` | Get all students |
| GET | `/students/{id}` | Get student by ID |
| POST | `/students/` | Create new student |
| PUT | `/students/{id}` | Update student |
| DELETE | `/students/{id}` | Delete student |
| POST | `/students/{student_id}/enroll/{course_id}` | Enroll in course |
| DELETE | `/students/{student_id}/enroll/{course_id}` | Unenroll from course |

### Teachers
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/teachers/` | Get all teachers |
| GET | `/teachers/{id}` | Get teacher by ID |
| POST | `/teachers/` | Create new teacher |
| PUT | `/teachers/{id}` | Update teacher |
| DELETE | `/teachers/{id}` | Delete teacher |

### Courses
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/courses/` | Get all courses |
| GET | `/courses/{id}` | Get course by ID |
| POST | `/courses/` | Create new course |
| PUT | `/courses/{id}` | Update course |
| DELETE | `/courses/{id}` | Delete course |
| GET | `/courses/{id}/students` | Get enrolled students |
| POST | `/courses/{course_id}/assign/{teacher_id}` | Assign teacher |

### Dashboard
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/dashboard` | Get statistics |

## 🔧 Configuration

### Backend Configuration

Edit `backend/database.py` to configure database connection:

```python
DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/school_db"
```

### CORS Configuration

To allow specific origins, modify `backend/app.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080"],  # Add your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### JWT Secret Key

Change the secret key in `backend/routes/auth.py` for production:

```python
SECRET_KEY = "your-secure-secret-key-here"
```

## 🧪 Testing the Application

1. Start MySQL and ensure the database is created
2. Start the backend server: `uvicorn app:app --reload`
3. Start the frontend server: `python -m http.server 8080`
4. Open `http://localhost:8080/index.html` in your browser
5. Login with default credentials: `admin` / `admin123`

## 📝 Database Schema

The database includes the following tables:

- **users**: Admin user accounts for authentication
- **students**: Student records (name, age, class, email)
- **teachers**: Teacher records (name, subject, email)
- **courses**: Course information with teacher assignments
- **enrollments**: Many-to-many relationship between students and courses

## 🔐 Security Features

- Password hashing using bcrypt
- JWT-based authentication
- SQL injection prevention via SQLAlchemy
- CORS protection
- Input validation using Pydantic

## 📄 License

This project is for educational purposes.

## 👤 Author

Created for demonstration purposes.

## 🆘 Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Check MySQL is running
   - Verify credentials in `database.py`
   - Ensure database `school_db` exists

2. **CORS Errors**
   - Update CORS origins in `app.py`
   - Ensure frontend is running on allowed port

3. **Module Not Found**
   - Ensure virtual environment is activated
   - Run `pip install -r requirements.txt`

4. **Port Already in Use**
   - Change port in uvicorn command: `--port 8001`
   - Or stop other services using port 8000