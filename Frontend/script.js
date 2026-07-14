// Global API Configuration
const API_BASE = "http://127.0.0.1:8000/api";

// Helper to make API requests with fetch
async function apiRequest(endpoint, method = "GET", data = null) {
    const url = `${API_BASE}${endpoint}`;
    const options = {
        method: method,
        headers: {
            "Content-Type": "application/json"
        }
    };
    if (data) {
        options.body = JSON.stringify(data);
    }
    
    try {
        const response = await fetch(url, options);
        if (!response.ok) {
            const errData = await response.json().catch(() => ({}));
            throw new Error(errData.error || `HTTP error! Status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error(`API Error on ${method} ${endpoint}:`, error);
        showToast(error.message, "error");
        throw error;
    }
}

// Global Toast Notifications System
function showToast(message, type = "info") {
    let container = document.getElementById("toast-container");
    if (!container) {
        container = document.createElement("div");
        container.id = "toast-container";
        container.className = "toast-container";
        document.body.appendChild(container);
    }
    
    const toast = document.createElement("div");
    toast.className = `toast toast-${type}`;
    
    let icon = "✨";
    if (type === "success") icon = "✅";
    if (type === "error") icon = "❌";
    if (type === "warning") icon = "⚠️";
    
    toast.innerHTML = `<span>${icon}</span> <div>${message}</div>`;
    container.appendChild(toast);
    
    // Trigger animation
    setTimeout(() => toast.classList.add("show"), 10);
    
    // Auto-remove
    setTimeout(() => {
        toast.classList.remove("show");
        setTimeout(() => toast.remove(), 400);
    }, 4000);
}

// Auth State Management
function getLoggedInStudent() {
    const data = localStorage.getItem("student");
    return data ? JSON.parse(data) : null;
}

function isAdminLoggedIn() {
    return localStorage.getItem("isAdmin") === "true";
}

function studentLogout() {
    localStorage.removeItem("student");
    localStorage.removeItem("isAdmin");
    showToast("Logged out successfully", "success");
    setTimeout(() => {
        window.location.href = "index.html";
    }, 1000);
}

// Generate Common Navigation Bar dynamically (to avoid repetitive code across HTML pages)
function renderNavBar() {
    const header = document.querySelector("header");
    if (!header) return;
    
    const student = getLoggedInStudent();
    const admin = isAdminLoggedIn();
    
    const currentPath = window.location.pathname.split("/").pop();
    
    let linksHtml = `
        <li><a href="index.html" class="${currentPath === "index.html" ? "active" : ""}">Home</a></li>
        <li><a href="courses.html" class="${currentPath === "courses.html" ? "active" : ""}">Courses</a></li>
    `;
    
    if (student) {
        linksHtml += `
            <li><a href="dashboard.html" class="${currentPath === "dashboard.html" ? "active" : ""}">Dashboard</a></li>
            <li><a href="enrollments.html" class="${currentPath === "enrollments.html" ? "active" : ""}">Enrollments</a></li>
            <li><a href="assignments.html" class="${currentPath === "assignments.html" ? "active" : ""}">Assignments</a></li>
        `;
    }
    
    if (admin) {
        linksHtml += `
            <li><a href="admin.html" class="${currentPath === "admin.html" ? "active" : ""}">Admin Dashboard</a></li>
        `;
    }
    
    let authHtml = "";
    if (student) {
        authHtml = `
            <span style="font-size:0.9rem; color:var(--text-muted);">👋 ${student.full_name}</span>
            <button class="btn btn-secondary btn-sm" onclick="studentLogout()">Logout</button>
        `;
    } else if (admin) {
        authHtml = `
            <span style="font-size:0.9rem; color:#f59e0b;">🛡️ Admin Mode</span>
            <button class="btn btn-secondary btn-sm" onclick="studentLogout()">Logout</button>
        `;
    } else {
        authHtml = `
            <a href="login.html" class="btn btn-secondary btn-sm">Login</a>
            <a href="register.html" class="btn btn-primary btn-sm">Register</a>
        `;
    }
    
    header.className = "header-glass";
    header.innerHTML = `
        <div class="nav-container">
            <a href="index.html" class="logo">
                <span>🎓</span> Antigravity LMS
            </a>
            <button class="menu-toggle" aria-label="Toggle Menu" onclick="toggleMobileMenu()">
                <span></span>
                <span></span>
                <span></span>
            </button>
            <ul class="nav-links">
                ${linksHtml}
            </ul>
            <div class="auth-buttons nav-auth-desktop">
                ${authHtml}
            </div>
        </div>
    `;
}

// Mobile Menu Toggle logic
function toggleMobileMenu() {
    const navLinks = document.querySelector(".nav-links");
    if (navLinks) {
        navLinks.classList.toggle("show");
    }
}

// Calculate course completion progress based on assignments
function calculateProgress(enrollment, assignments, courses) {
    if (enrollment.course_status === "Completed") return 100;
    if (enrollment.course_status === "Cancelled") return 0;
    
    // Find all assignments linked to this course
    const course = courses.find(c => c.course_id === enrollment.course || c.course_name === enrollment.course_name);
    if (!course) return 30; // fallback default representation
    
    const courseAssignments = assignments.filter(a => a.course === course.course_id || a.course_name === course.course_name);
    if (courseAssignments.length === 0) return 40; // Default baseline progress if no assignments
    
    const submittedOrEvaluated = courseAssignments.filter(a => a.status === "Submitted" || a.status === "Evaluated");
    return Math.round((submittedOrEvaluated.length / courseAssignments.length) * 100);
}

// On DOM Loaded
document.addEventListener("DOMContentLoaded", () => {
    renderNavBar();
});
