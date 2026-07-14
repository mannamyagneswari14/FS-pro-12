from rest_framework import serializers
from .models import Student, Instructor, Course, Enrollment, Assignment

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    instructor_name = serializers.CharField(source='instructor.instructor_name', read_only=True)
    
    class Meta:
        model = Course
        fields = ['course_id', 'course_name', 'instructor', 'instructor_name', 'category', 'duration', 'price', 'level']

class EnrollmentSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.full_name', read_only=True)
    course_name = serializers.CharField(source='course.course_name', read_only=True)
    
    class Meta:
        model = Enrollment
        fields = ['enrollment_id', 'student', 'student_name', 'course', 'course_name', 'enrollment_date', 'payment_status', 'course_status']

class AssignmentSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.full_name', read_only=True)
    course_name = serializers.CharField(source='course.course_name', read_only=True)
    
    class Meta:
        model = Assignment
        fields = ['assignment_id', 'course', 'course_name', 'student', 'student_name', 'assignment_title', 'submission_date', 'marks', 'status']
