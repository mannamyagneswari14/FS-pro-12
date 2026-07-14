from django.urls import path
from . import views

urlpatterns = [
    # Students
    path('students/', views.get_students, name='get_students'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/update/<int:pk>/', views.update_student, name='update_student'),
    path('students/delete/<int:pk>/', views.delete_student, name='delete_student'),
    path('students/login/', views.student_login, name='student_login'),

    # Instructors
    path('instructors/', views.get_instructors, name='get_instructors'),
    path('instructors/add/', views.add_instructor, name='add_instructor'),
    path('instructors/update/<int:pk>/', views.update_instructor, name='update_instructor'),
    path('instructors/delete/<int:pk>/', views.delete_instructor, name='delete_instructor'),

    # Courses
    path('courses/', views.get_courses, name='get_courses'),
    path('courses/add/', views.add_course, name='add_course'),
    path('courses/update/<int:pk>/', views.update_course, name='update_course'),
    path('courses/delete/<int:pk>/', views.delete_course, name='delete_course'),

    # Enrollments
    path('enrollments/', views.get_enrollments, name='get_enrollments'),
    path('enrollments/add/', views.add_enrollment, name='add_enrollment'),
    path('enrollments/update/<int:pk>/', views.update_enrollment, name='update_enrollment'),
    path('enrollments/delete/<int:pk>/', views.delete_enrollment, name='delete_enrollment'),

    # Assignments
    path('assignments/', views.get_assignments, name='get_assignments'),
    path('assignments/add/', views.add_assignment, name='add_assignment'),
    path('assignments/update/<int:pk>/', views.update_assignment, name='update_assignment'),
    path('assignments/delete/<int:pk>/', views.delete_assignment, name='delete_assignment'),
]
