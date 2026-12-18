from rest_framework import serializers
from .models import School, Student, StudentProfile, Course


class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = '__all__'


class StudentProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentProfile
        fields = '__all__'


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'



class StudentSerializer(serializers.ModelSerializer):

    school = serializers.PrimaryKeyRelatedField(
        queryset=School.objects.all()
    )

    profile = StudentProfileSerializer(read_only=True)

    courses = CourseSerializer(many=True, read_only=True)

    class Meta:
        model = Student
        fields = '__all__'
class StudentNameSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Student
        fields = ['id', 'name']