import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lms.settings')
django.setup()

from api.models import Student, Instructor, Course, Enrollment, Assignment

def seed_database():
    print("Clearing old data...")
    Assignment.objects.all().delete()
    Enrollment.objects.all().delete()
    Course.objects.all().delete()
    Instructor.objects.all().delete()
    Student.objects.all().delete()

    print("Seeding students...")
    s1 = Student.objects.create(
        full_name="John Doe",
        email="john.doe@example.com",
        phone="1234567890",
        qualification="B.Tech Computer Science",
        password="password123"
    )
    s2 = Student.objects.create(
        full_name="Jane Smith",
        email="jane.smith@example.com",
        phone="9876543210",
        qualification="BCA Graduate",
        password="password123"
    )

    print("Seeding instructors...")
    i1 = Instructor.objects.create(
        instructor_name="Dr. Angela Yu",
        specialization="Full Stack Web Development",
        experience=8,
        email="angela.yu@lms.com",
        phone="+1-555-0101"
    )
    i2 = Instructor.objects.create(
        instructor_name="Prof. Andrew Ng",
        specialization="Artificial Intelligence & Machine Learning",
        experience=15,
        email="andrew.ng@lms.com",
        phone="+1-555-0102"
    )
    i3 = Instructor.objects.create(
        instructor_name="Brad Traversy",
        specialization="UI/UX Design & Frontend Development",
        experience=12,
        email="brad@lms.com",
        phone="+1-555-0103"
    )

    print("Seeding courses...")
    c1 = Course.objects.create(
        course_name="Full-Stack Web Development Bootcamp",
        instructor=i1,
        category="Development",
        duration="12 Weeks",
        price=99.99,
        level="Beginner"
    )
    c2 = Course.objects.create(
        course_name="Python for Data Science and Machine Learning",
        instructor=i2,
        category="Data Science",
        duration="8 Weeks",
        price=149.99,
        level="Intermediate"
    )
    c3 = Course.objects.create(
        course_name="UI/UX Design Masterclass with Figma",
        instructor=i3,
        category="Design",
        duration="6 Weeks",
        price=79.99,
        level="Beginner"
    )
    c4 = Course.objects.create(
        course_name="Advanced Django & REST Framework APIs",
        instructor=i1,
        category="Development",
        duration="10 Weeks",
        price=129.99,
        level="Advanced"
    )

    print("Seeding enrollments...")
    # John enrolled in two courses
    Enrollment.objects.create(
        student=s1,
        course=c1,
        payment_status="Paid",
        course_status="Active"
    )
    Enrollment.objects.create(
        student=s1,
        course=c2,
        payment_status="Paid",
        course_status="Completed"
    )
    # Jane enrolled in one course
    Enrollment.objects.create(
        student=s2,
        course=c3,
        payment_status="Pending",
        course_status="Active"
    )

    print("Seeding assignments...")
    # John's assignments
    Assignment.objects.create(
        course=c1,
        student=s1,
        assignment_title="Build a Responsive Portfolio Webpage",
        marks=95,
        status="Evaluated"
    )
    Assignment.objects.create(
        course=c1,
        student=s1,
        assignment_title="Create a Calculator Application in JS",
        marks=0,
        status="Submitted"
    )
    Assignment.objects.create(
        course=c2,
        student=s1,
        assignment_title="Exploratory Data Analysis with Pandas",
        marks=92,
        status="Evaluated"
    )
    # Jane's assignments
    Assignment.objects.create(
        course=c3,
        student=s2,
        assignment_title="Wireframe Design for LMS Mobile App",
        marks=0,
        status="Pending"
    )

    print("Seeding completed successfully!")

if __name__ == "__main__":
    seed_database()
