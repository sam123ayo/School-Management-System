-- filepath: SProject/database/schema.sql
-- School Management System Database Schema
-- MySQL Database

-- Create database
CREATE DATABASE IF NOT EXISTS school_db;
USE school_db;

-- ============================================
-- USERS TABLE (for authentication)
-- ============================================
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    hashed_password VARCHAR(255) NOT NULL,
    is_active INT DEFAULT 1 COMMENT '1 = active, 0 = inactive',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_username (username),
    INDEX idx_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- STUDENTS TABLE
-- ============================================
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL CHECK (age > 0 AND age <= 150),
    class_name VARCHAR(50) NOT NULL COMMENT 'Class/grade level',
    email VARCHAR(100) NOT NULL UNIQUE,
    email = username
    password = login password
    UPDATE students SET password = '1234';
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_email (email),
    INDEX idx_class (class_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- TEACHERS TABLE
-- ============================================
CREATE TABLE IF NOT EXISTS teachers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    subject VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    email = username
    password = login password
    UPDATE teachers SET password = '1234';
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_email (email),
    INDEX idx_subject (subject)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- COURSES TABLE
-- ============================================
CREATE TABLE IF NOT EXISTS courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description VARCHAR(500),
    teacher_id INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (teacher_id) REFERENCES teachers(id) ON DELETE SET NULL,
    INDEX idx_teacher (teacher_id),
    INDEX idx_name (name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- ENROLLMENTS TABLE (Many-to-Many)
-- ============================================
CREATE TABLE IF NOT EXISTS enrollments (
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    enrolled_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
    INDEX idx_course (course_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================
-- INSERT DEFAULT ADMIN USER
-- Default credentials: admin / admin123
-- ============================================
INSERT INTO users (username, email, hashed_password, is_active) 
VALUES ('admin', 'admin@school.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYIq.z7NQe6', 1)
ON DUPLICATE KEY UPDATE username = username;

-- ============================================
-- SAMPLE DATA (Optional - for testing)
-- ============================================

-- Insert sample teachers
INSERT INTO teachers (name, subject, email) VALUES
('John Smith', 'Mathematics', 'john.smith@school.com'),
('Sarah Johnson', 'English', 'sarah.johnson@school.com'),
('Michael Brown', 'Science', 'michael.brown@school.com'),
('Emily Davis', 'History', 'emily.davis@school.com'),
('David Wilson', 'Computer Science', 'david.wilson@school.com')
ON DUPLICATE KEY UPDATE email = email;

-- Insert sample students
INSERT INTO students (name, age, class_name, email) VALUES
('Alice Anderson', 15, 'Grade 10', 'alice.anderson@student.com'),
('Bob Baker', 16, 'Grade 10', 'bob.baker@student.com'),
('Charlie Clark', 14, 'Grade 9', 'charlie.clark@student.com'),
('Diana Davis', 15, 'Grade 10', 'diana.davis@student.com'),
('Edward Evans', 17, 'Grade 11', 'edward.evans@student.com'),
('Fiona Foster', 14, 'Grade 9', 'fiona.foster@student.com'),
('George Green', 16, 'Grade 10', 'george.green@student.com'),
('Hannah Harris', 15, 'Grade 10', 'hannah.harris@student.com')
ON DUPLICATE KEY UPDATE email = email;

-- Insert sample courses
INSERT INTO courses (name, description, teacher_id) VALUES
('Mathematics 101', 'Basic mathematics including algebra and geometry', 1),
('English Literature', 'Introduction to English literature and composition', 2),
('Biology Fundamentals', 'Introduction to biological sciences', 3),
('World History', 'Survey of world history from ancient times', 4),
('Introduction to Programming', 'Basic programming concepts using Python', 5)
ON DUPLICATE KEY UPDATE name = name;

-- Enroll some students in courses
INSERT INTO enrollments (student_id, course_id) VALUES
(1, 1), (1, 2), (1, 5),
(2, 1), (2, 3),
(3, 2), (3, 4),
(4, 1), (4, 2), (4, 3),
(5, 1), (5, 5),
(6, 2), (6, 4),
(7, 3), (7, 5),
(8, 1), (8, 2), (8, 3), (8, 4)
ON DUPLICATE KEY UPDATE student_id = student_id;

-- ============================================
-- VIEW: Course enrollment summary
-- ============================================
CREATE OR REPLACE VIEW course_enrollments AS
SELECT 
    c.id AS course_id,
    c.name AS course_name,
    t.name AS teacher_name,
    COUNT(e.student_id) AS enrollment_count
FROM courses c
LEFT JOIN teachers t ON c.teacher_id = t.id
LEFT JOIN enrollments e ON c.id = e.course_id
GROUP BY c.id, c.name, t.name;

-- ============================================
-- VIEW: Student course summary
-- ============================================
CREATE OR REPLACE VIEW student_courses AS
SELECT 
    s.id AS student_id,
    s.name AS student_name,
    s.class_name,
    COUNT(e.course_id) AS course_count
FROM students s
LEFT JOIN enrollments e ON s.id = e.student_id
GROUP BY s.id, s.name, s.class_name;