# Learning Management System (LMS) - Full Stack Major Project

A modern, full-stack Learning Management System (LMS) designed using a Python Django REST Framework backend (with SQLite database and Function-Based Views) and a glassmorphic HTML5/CSS3/JavaScript ES6 frontend.

---

## 📁 Repository Structure

```
FS-12/
├── Backend/
│   ├── manage.py
│   ├── db.sqlite3
│   ├── seed_db.py
│   ├── lms/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── ...
│   └── api/
│       ├── models.py
│       ├── serializers.py
│       ├── views.py
│       └── urls.py
└── Frontend/
    ├── index.html
    ├── login.html
    ├── register.html
    ├── courses.html
    ├── enrollments.html
    ├── assignments.html
    ├── dashboard.html
    ├── admin.html
    ├── style.css
    └── script.js
```

---

## 🛠️ Installation & Setup

### 1. Prerequisites
Ensure you have **Python 3.10+** installed on your machine.

### 2. Backend Setup
1. Open a terminal and navigate to the `Backend` directory:
   ```bash
   cd Backend
   ```
2. Run database migrations:
   ```bash
   python manage.py migrate
   ```
3. Seed the database with sample data:
   ```bash
   python seed_db.py
   ```
4. Start the Django development server:
   ```bash
   python manage.py runserver
   ```
   *The backend will run on `http://127.0.0.1:8000/`.*

### 3. Frontend Setup
1. Launch any local server inside the `Frontend` directory (e.g. **Live Server** extension in VS Code).
2. The default address should be `http://127.0.0.1:5500` (or `http://localhost:5500`).
3. CORS is pre-configured on the backend to allow all origins, ensuring seamless API communication.

---

## 👤 Sample Testing Credentials

To test the system immediately without manual registration:

### Student Login
- **Email:** `john.doe@example.com`
- **Password:** `password123`

### Admin Login
- **Email:** `admin@lms.com`
- **Password:** `admin123`

---

## 🔌 API Documentation

All backend API paths are prefixed with `/api/`.

### 1. Student Endpoints
* **`GET /api/students/`**: List all students.
* **`POST /api/students/add/`**: Register a student.
* **`PUT /api/students/update/<id>/`**: Update student details.
* **`DELETE /api/students/delete/<id>/`**: Delete a student.
* **`POST /api/students/login/`**: Validate student credentials.

### 2. Instructor Endpoints
* **`GET /api/instructors/`**: List all instructors.
* **`POST /api/instructors/add/`**: Register an instructor.
* **`PUT /api/instructors/update/<id>/`**: Update instructor details.
* **`DELETE /api/instructors/delete/<id>/`**: Delete an instructor.

### 3. Course Endpoints
* **`GET /api/courses/`**: List all courses.
* **`POST /api/courses/add/`**: Add a course.
* **`PUT /api/courses/update/<id>/`**: Update course details.
* **`DELETE /api/courses/delete/<id>/`**: Delete a course.

### 4. Enrollment Endpoints
* **`GET /api/enrollments/`**: List enrollments (supports `?student_id=<id>` filter).
* **`POST /api/enrollments/add/`**: Enroll a student in a course.
* **`PUT /api/enrollments/update/<id>/`**: Update enrollment status.
* **`DELETE /api/enrollments/delete/<id>/`**: Remove enrollment.

### 5. Assignment Endpoints
* **`GET /api/assignments/`**: List assignments (supports `?student_id=<id>` filter).
* **`POST /api/assignments/add/`**: Add a student assignment.
* **`PUT /api/assignments/update/<id>/`**: Update assignment status/marks.
* **`DELETE /api/assignments/delete/<id>/`**: Delete assignment.

---

## 🧪 Postman JSON Testing Payloads

### 1. Add Student (`POST /api/students/add/`)
```json
{
  "full_name": "Alice Johnson",
  "email": "alice.johnson@example.com",
  "phone": "+1-555-9090",
  "qualification": "B.Sc Mathematics",
  "password": "securepassword"
}
```

### 2. Add Course (`POST /api/courses/add/`)
```json
{
  "course_name": "Introduction to Cyber Security",
  "instructor": 1,
  "category": "Security",
  "duration": "8 Weeks",
  "price": 119.99,
  "level": "Beginner"
}
```

### 3. Update Enrollment Course Status (`PATCH /api/enrollments/update/1/`)
```json
{
  "course_status": "Completed"
}
```

### 4. Evaluate Assignment Grades (`PATCH /api/assignments/update/1/`)
```json
{
  "marks": 98,
  "status": "Evaluated"
}
```
