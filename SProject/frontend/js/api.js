// filepath: SProject/frontend/js/api.js
/**
 * API Module for School Management System
 * Handles all HTTP requests to the FastAPI backend
 */

const API_BASE_URL = 'http://localhost:8000';

// Get auth token from localStorage
function getToken() {
    return localStorage.getItem('token');
}

// Make authenticated API request
async function apiRequest(endpoint, method = 'GET', body = null) {
    const token = getToken();

    const options = {
        method: method,
        headers: {
            'Content-Type': 'application/json',
        }
    };

    // Add authorization header if token exists
    if (token) {
        options.headers['Authorization'] = `Bearer ${token}`;
    }

    // Add body for POST/PUT requests
    if (body && (method === 'POST' || method === 'PUT')) {
        options.body = JSON.stringify(body);
    }

    const response = await fetch(`${API_BASE_URL}${endpoint}`, options);

    // Handle response
    if (!response.ok) {
        const error = await response.json().catch(() => ({ detail: 'An error occurred' }));

        // Handle 401 Unauthorized - redirect to login
        if (response.status === 401) {
            localStorage.removeItem('token');
            localStorage.removeItem('username');
            window.location.href = 'login.html';
            throw new Error('Session expired. Please login again.');
        }

        throw new Error(error.detail || `HTTP error! status: ${response.status}`);
    }

    // Return parsed JSON for successful responses
    if (response.status === 204) {
        return null; // No content
    }

    return await response.json();
}

// ==================== Authentication ====================

/**
 * Login user and get access token
 * @param {string} username - User's username
 * @param {string} password - User's password
 * @returns {Object} Token response
 */
async function login(username, password) {
    const formData = new URLSearchParams();
    formData.append('username', username);
    formData.append('password', password);

    const response = await fetch(`${API_BASE_URL}/auth/login`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: formData
    });

    if (!response.ok) {
        const error = await response.json().catch(() => ({ detail: 'Login failed' }));
        throw new Error(error.detail || 'Login failed');
    }

    return await response.json();
}

/**
 * Register a new user
 * @param {Object} userData - User registration data
 * @returns {Object} Created user
 */
async function registerUser(userData) {
    return await apiRequest('/auth/register', 'POST', userData);
}

// ==================== Dashboard ====================

/**
 * Get dashboard statistics
 * @returns {Object} Dashboard stats
 */
async function getDashboardStats() {
    return await apiRequest('/dashboard');
}

// ==================== Students ====================

/**
 * Get all students
 * @returns {Array} List of students
 */
async function getStudents() {
    return await apiRequest('/students/');
}

/**
 * Get a single student by ID
 * @param {number} id - Student ID
 * @returns {Object} Student data
 */
async function getStudent(id) {
    return await apiRequest(`/students/${id}`);
}

/**
 * Create a new student
 * @param {Object} studentData - Student data
 * @returns {Object} Created student
 */
async function createStudent(studentData) {
    return await apiRequest('/students/', 'POST', studentData);
}

/**
 * Update an existing student
 * @param {number} id - Student ID
 * @param {Object} studentData - Updated student data
 * @returns {Object} Updated student
 */
async function updateStudent(id, studentData) {
    return await apiRequest(`/students/${id}`, 'PUT', studentData);
}

/**
 * Delete a student
 * @param {number} id - Student ID
 */
async function deleteStudent(id) {
    return await apiRequest(`/students/${id}`, 'DELETE');
}

/**
 * Enroll a student in a course
 * @param {number} studentId - Student ID
 * @param {number} courseId - Course ID
 * @returns {Object} Success message
 */
async function enrollStudent(studentId, courseId) {
    return await apiRequest(`/students/${studentId}/enroll/${courseId}`, 'POST');
}

/**
 * Unenroll a student from a course
 * @param {number} studentId - Student ID
 * @param {number} courseId - Course ID
 * @returns {Object} Success message
 */
async function unenrollStudent(studentId, courseId) {
    return await apiRequest(`/students/${studentId}/enroll/${courseId}`, 'DELETE');
}

// ==================== Teachers ====================

/**
 * Get all teachers
 * @returns {Array} List of teachers
 */
async function getTeachers() {
    return await apiRequest('/teachers/');
}

/**
 * Get a single teacher by ID
 * @param {number} id - Teacher ID
 * @returns {Object} Teacher data
 */
async function getTeacher(id) {
    return await apiRequest(`/teachers/${id}`);
}

/**
 * Create a new teacher
 * @param {Object} teacherData - Teacher data
 * @returns {Object} Created teacher
 */
async function createTeacher(teacherData) {
    return await apiRequest('/teachers/', 'POST', teacherData);
}

/**
 * Update an existing teacher
 * @param {number} id - Teacher ID
 * @param {Object} teacherData - Updated teacher data
 * @returns {Object} Updated teacher
 */
async function updateTeacher(id, teacherData) {
    return await apiRequest(`/teachers/${id}`, 'PUT', teacherData);
}

/**
 * Delete a teacher
 * @param {number} id - Teacher ID
 */
async function deleteTeacher(id) {
    return await apiRequest(`/teachers/${id}`, 'DELETE');
}

// ==================== Courses ====================

/**
 * Get all courses
 * @returns {Array} List of courses
 */
async function getCourses() {
    return await apiRequest('/courses/');
}

/**
 * Get a single course by ID
 * @param {number} id - Course ID
 * @returns {Object} Course data
 */
async function getCourse(id) {
    return await apiRequest(`/courses/${id}`);
}

/**
 * Create a new course
 * @param {Object} courseData - Course data
 * @returns {Object} Created course
 */
async function createCourse(courseData) {
    return await apiRequest('/courses/', 'POST', courseData);
}

/**
 * Update an existing course
 * @param {number} id - Course ID
 * @param {Object} courseData - Updated course data
 * @returns {Object} Updated course
 */
async function updateCourse(id, courseData) {
    return await apiRequest(`/courses/${id}`, 'PUT', courseData);
}

/**
 * Delete a course
 * @param {number} id - Course ID
 */
async function deleteCourse(id) {
    return await apiRequest(`/courses/${id}`, 'DELETE');
}

/**
 * Get students enrolled in a course
 * @param {number} courseId - Course ID
 * @returns {Array} List of enrolled students
 */
async function getCourseStudents(courseId) {
    return await apiRequest(`/courses/${courseId}/students`);
}

/**
 * Assign a teacher to a course
 * @param {number} courseId - Course ID
 * @param {number} teacherId - Teacher ID
 * @returns {Object} Success message
 */
async function assignTeacherToCourse(courseId, teacherId) {
    return await apiRequest(`/courses/${courseId}/assign/${teacherId}`, 'POST');
}