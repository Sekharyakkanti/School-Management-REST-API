from django.contrib import admin

# Register your models here.
from .models import School, Student, StudentProfile, Course

admin.site.register(School)
admin.site.register(Student)
admin.site.register(StudentProfile)
admin.site.register(Course)