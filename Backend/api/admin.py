from django.contrib import admin
from .models import Student, Instructor, Course, Enrollment, Assignment

admin.site.register(Student)
admin.site.register(Instructor)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Assignment)

