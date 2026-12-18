
from django.db import models


# 1. School Model
class School(models.Model):
    school_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.school_name


# 2. Student Model - One-to-Many
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)

    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name='students'
    )

    def __str__(self):
        return self.name


# 3. StudentProfile Model - One-to-One
class StudentProfile(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    phone_number = models.CharField(max_length=15)
    address = models.CharField(max_length=200)
    date_of_birth = models.DateField()

    def __str__(self):
        return self.student.name + " Profile"


# 4. Course Model - Many-to-Many
class Course(models.Model):
    course_name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)

    students = models.ManyToManyField(
        Student,
        related_name='courses'
    )

    def __str__(self):
        return self.course_name
