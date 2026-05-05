// filepath: SProject/frontend/js/app.js
/**
 * Application Module for School Management System
 * Handles UI interactions and page-specific logic
 */

// ==================== Authentication ====================

/**
 * Check if user is authenticated
 * Redirect to login if not
 */
function requireAuth() {
    const token = localStorage.getItem('token');
    if (!token) {
        window.location.href = 'login.html';
        return false;
    }
    return true;
}

/**
 * Get current user role
 */
function getUserRole() {
    return localStorage.getItem('role') || 'student';
}

/**
 * Check if user can edit (teacher or admin)
 */
function canEdit() {
    const role = getUserRole();
    return role === 'admin' || role === 'teacher';
}

/**
 * Check if user can delete (admin only)
 */
function canDelete() {
    const role = getUserRole();
    return role === 'admin';
}

/**
 * Check if user can create (teacher or admin)
 */
function canCreate() {
    const role = getUserRole();
    return role === 'admin' || role === 'teacher';
}

/**
 * Logout user and redirect to login
 */
function logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('username');
    localStorage.removeItem('role');
    window.location.href = 'login.html';
}

// ==================== Modal Functions ====================

/**
 * Show a modal by ID
 * @param {string} modalId - The ID of the modal to show
 */
function showModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'block';
    }
}

/**
 * Close a modal by ID
 * @param {string} modalId - The ID of the modal to close
 */
function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'none';
    }
}

// Close modal when clicking outside
window.onclick = function(event) {
    if (event.target.classList.contains('modal')) {
        event.target.style.display = 'none';
    }
};

// ==================== Student Functions ====================

/**
 * Load and display all students
 */
async function loadStudents() {
    const tbody = document.getElementById('studentTableBody');
    
    try {
        const students = await getStudents();
        
        if (students.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" class="text-center">No students found. Add your first student!</td></tr>';
            return;
        }
        
        tbody.innerHTML = students.map(student => {
            let actions = '';
            if (canEdit()) {
                actions += `<button class="btn btn-secondary btn-action" onclick="editStudent(${student.id})">Edit</button> `;
            }
            if (canDelete()) {
                actions += `<button class="btn btn-danger btn-action" onclick="confirmDeleteStudent(${student.id}, '${student.name}')">Delete</button>`;
            }

            return `
            <tr>
                <td>${student.id}</td>
                <td>${student.name}</td>
                <td>${student.age}</td>
                <td>${student.class_name}</td>
                <td>${student.email}</td>
                <td class="actions">${actions}</td>
            </tr>`;
        }).join('');

    } catch (error) {
        tbody.innerHTML = `<tr><td colspan="6" class="text-center" style="color: red;">Error: ${error.message}</td></tr>`;
    }
}

/**
 * Show modal to add a new student
 */
function showStudentModal() {
    document.getElementById('modalTitle').textContent = 'Add Student';
    document.getElementById('studentId').value = '';
    document.getElementById('studentForm').reset();
    showModal('studentModal');
}

/**
 * Edit an existing student
 * @param {number} id - Student ID
 */
async function editStudent(id) {
    try {
        const student = await getStudent(id);
        
        document.getElementById('modalTitle').textContent = 'Edit Student';
        document.getElementById('studentId').value = student.id;
        document.getElementById('studentName').value = student.name;
        document.getElementById('studentAge').value = student.age;
        document.getElementById('studentClass').value = student.class_name;
        document.getElementById('studentEmail').value = student.email;
        
        showModal('studentModal');
    } catch (error) {
        alert('Error loading student: ' + error.message);
    }
}

/**
 * Confirm and delete a student
 * @param {number} id - Student ID
 * @param {string} name - Student name
 */
async function confirmDeleteStudent(id, name) {
    if (confirm(`Are you sure you want to delete student "${name}"?`)) {
        try {
            await deleteStudent(id);
            loadStudents();
        } catch (error) {
            alert('Error deleting student: ' + error.message);
        }
    }
}

// ==================== Teacher Functions ====================

/**
 * Load and display all teachers
 */
async function loadTeachers() {
    const tbody = document.getElementById('teacherTableBody');
    
    try {
        const teachers = await getTeachers();
        
        if (teachers.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" class="text-center">No teachers found. Add your first teacher!</td></tr>';
            return;
        }
        
        tbody.innerHTML = teachers.map(teacher => `
            <tr>
                <td>${teacher.id}</td>
                <td>${teacher.name}</td>
                <td>${teacher.subject}</td>
                <td>${teacher.email}</td>
                <td class="actions">
                    <button class="btn btn-secondary btn-action" onclick="editTeacher(${teacher.id})">Edit</button>
                    <button class="btn btn-danger btn-action" onclick="confirmDeleteTeacher(${teacher.id}, '${teacher.name}')">Delete</button>
                </td>
            </tr>
        `).join('');
    } catch (error) {
        tbody.innerHTML = `<tr><td colspan="5" class="text-center" style="color: red;">Error: ${error.message}</td></tr>`;
    }
}

/**
 * Show modal to add a new teacher
 */
function showTeacherModal() {
    document.getElementById('modalTitle').textContent = 'Add Teacher';
    document.getElementById('teacherId').value = '';
    document.getElementById('teacherForm').reset();
    showModal('teacherModal');
}

/**
 * Edit an existing teacher
 * @param {number} id - Teacher ID
 */
async function editTeacher(id) {
    try {
        const teacher = await getTeacher(id);
        
        document.getElementById('modalTitle').textContent = 'Edit Teacher';
        document.getElementById('teacherId').value = teacher.id;
        document.getElementById('teacherName').value = teacher.name;
        document.getElementById('teacherSubject').value = teacher.subject;
        document.getElementById('teacherEmail').value = teacher.email;
        
        showModal('teacherModal');
    } catch (error) {
        alert('Error loading teacher: ' + error.message);
    }
}

/**
 * Confirm and delete a teacher
 * @param {number} id - Teacher ID
 * @param {string} name - Teacher name
 */
async function confirmDeleteTeacher(id, name) {
    if (confirm(`Are you sure you want to delete teacher "${name}"?`)) {
        try {
            await deleteTeacher(id);
            loadTeachers();
        } catch (error) {
            alert('Error deleting teacher: ' + error.message);
        }
    }
}

// ==================== Course Functions ====================

/**
 * Load and display all courses with teacher info
 */
async function loadCourses() {
    const tbody = document.getElementById('courseTableBody');
    
    try {
        const courses = await getCourses();
        const teachers = await getTeachers();
        
        // Create teacher lookup
        const teacherMap = {};
        teachers.forEach(t => {
            teacherMap[t.id] = t.name;
        });
        
        if (courses.length === 0) {
            tbody.innerHTML = '<tr><td colspan="6" class="text-center">No courses found. Add your first course!</td></tr>';
            return;
        }
        
        // Get student counts for each course
        const coursesWithStudents = await Promise.all(
            courses.map(async (course) => {
                try {
                    const students = await getCourseStudents(course.id);
                    return { ...course, studentCount: students.length };
                } catch {
                    return { ...course, studentCount: 0 };
                }
            })
        );
        
        tbody.innerHTML = coursesWithStudents.map(course => `
            <tr>
                <td>${course.id}</td>
                <td>${course.name}</td>
                <td>${course.description || '-'}</td>
                <td>${course.teacher_id ? (teacherMap[course.teacher_id] || 'Unknown') : 'Not Assigned'}</td>
                <td>${course.studentCount}</td>
                <td class="actions">
                    <button class="btn btn-secondary btn-action" onclick="editCourse(${course.id})">Edit</button>
                    <button class="btn btn-primary btn-action" onclick="showEnrollModal(${course.id})">Enroll</button>
                    <button class="btn btn-danger btn-action" onclick="confirmDeleteCourse(${course.id}, '${course.name}')">Delete</button>
                </td>
            </tr>
        `).join('');
        
        // Populate teacher dropdown
        const teacherSelect = document.getElementById('courseTeacher');
        teacherSelect.innerHTML = '<option value="">-- Select Teacher --</option>' +
            teachers.map(t => `<option value="${t.id}">${t.name}</option>`).join('');
        
    } catch (error) {
        tbody.innerHTML = `<tr><td colspan="6" class="text-center" style="color: red;">Error: ${error.message}</td></tr>`;
    }
}

/**
 * Show modal to add a new course
 */
function showCourseModal() {
    document.getElementById('modalTitle').textContent = 'Add Course';
    document.getElementById('courseId').value = '';
    document.getElementById('courseForm').reset();
    showModal('courseModal');
}

/**
 * Edit an existing course
 * @param {number} id - Course ID
 */
async function editCourse(id) {
    try {
        const course = await getCourse(id);
        
        document.getElementById('modalTitle').textContent = 'Edit Course';
        document.getElementById('courseId').value = course.id;
        document.getElementById('courseName').value = course.name;
        document.getElementById('courseDescription').value = course.description || '';
        document.getElementById('courseTeacher').value = course.teacher_id || '';
        
        showModal('courseModal');
    } catch (error) {
        alert('Error loading course: ' + error.message);
    }
}

/**
 * Confirm and delete a course
 * @param {number} id - Course ID
 * @param {string} name - Course name
 */
async function confirmDeleteCourse(id, name) {
    if (confirm(`Are you sure you want to delete course "${name}"?`)) {
        try {
            await deleteCourse(id);
            loadCourses();
        } catch (error) {
            alert('Error deleting course: ' + error.message);
        }
    }
}

/**
 * Show enrollment modal for a course
 * @param {number} courseId - Course ID
 */
async function showEnrollModal(courseId) {
    document.getElementById('enrollCourseId').value = courseId;
    
    try {
        const [students, courseStudents] = await Promise.all([
            getStudents(),
            getCourseStudents(courseId)
        ]);
        
        const enrolledIds = new Set(courseStudents.map(s => s.id));
        
        const studentList = document.getElementById('studentList');
        studentList.innerHTML = students.map(student => `
            <div class="checkbox-item">
                <input type="checkbox" id="student_${student.id}" 
                       value="${student.id}" ${enrolledIds.has(student.id) ? 'checked' : ''}>
                <label for="student_${student.id}">${student.name} (${student.class_name})</label>
            </div>
        `).join('');
        
        showModal('enrollModal');
    } catch (error) {
        alert('Error loading students: ' + error.message);
    }
}

/**
 * Save student enrollments for a course
 */
async function saveEnrollments() {
    const courseId = document.getElementById('enrollCourseId').value;
    const checkboxes = document.querySelectorAll('#studentList input[type="checkbox"]:checked');
    const selectedStudentIds = Array.from(checkboxes).map(cb => parseInt(cb.value));
    
    try {
        // Get current enrolled students
        const currentStudents = await getCourseStudents(courseId);
        const currentIds = new Set(currentStudents.map(s => s.id));
        
        // Enroll new students
        for (const studentId of selectedStudentIds) {
            if (!currentIds.has(studentId)) {
                await enrollStudent(studentId, parseInt(courseId));
            }
        }
        
        // Unenroll deselected students
        for (const student of currentStudents) {
            if (!selectedStudentIds.includes(student.id)) {
                await unenrollStudent(student.id, parseInt(courseId));
            }
        }
        
        closeModal('enrollModal');
        loadCourses();
    } catch (error) {
        alert('Error saving enrollments: ' + error.message);
    }
}