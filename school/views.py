
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import School, Student
from .serializers import SchoolSerializer, StudentSerializer , StudentNameSerializer


# 1. School List and Create API
class SchoolListCreateAPIView(APIView):

    # GET: Display all schools
    def get(self, request):

        schools = School.objects.all()

        serializer = SchoolSerializer(schools, many=True)

        return Response(serializer.data)

    # POST: Create a new school
    def post(self, request):

        serializer = SchoolSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# 2. School Detail, Update and Delete API
class SchoolDetailAPIView(APIView):

    # GET: Display one school
    def get(self, request, pk):

        school = get_object_or_404(School, pk=pk)

        serializer = SchoolSerializer(school)

        return Response(serializer.data)

    # PUT: Update complete school information
    def put(self, request, pk):

        school = get_object_or_404(School, pk=pk)

        serializer = SchoolSerializer(
            school,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # PATCH: Update selected school information
    def patch(self, request, pk):

        school = get_object_or_404(School, pk=pk)

        serializer = SchoolSerializer(
            school,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE: Delete school
    def delete(self, request, pk):

        school = get_object_or_404(School, pk=pk)

        school.delete()

        return Response(
            {"message": "School deleted successfully"},
            status=status.HTTP_200_OK
        )


# 3. Student List API
class StudentListAPIView(APIView):

    # GET: Display all students with school, profile and courses
    def get(self, request):

        students = Student.objects.select_related(
            'school', 'profile'
        ).prefetch_related('courses')

        serializer = StudentSerializer(
            students,
            many=True
        )

        return Response(serializer.data)

# Student CRUD API

from .models import Student
from .serializers import StudentSerializer


class StudentListCreateAPIView(APIView):
    
    # GET - Display all students
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    # POST - Create a new student
    def post(self, request):
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

# 2. Student Detail, Update and Delete API
class StudentDetailAPIView(APIView):

    # GET: Display one student
    def get(self, request, pk):

        student = get_object_or_404(Student, pk=pk)

        serializer = StudentSerializer(student)

        return Response(serializer.data)


    # PUT: Update complete student information
    def put(self, request, pk):

        student = get_object_or_404(Student, pk=pk)

        serializer = StudentSerializer(
            student,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    # PATCH: Update selected student information
    def patch(self, request, pk):

        student = get_object_or_404(Student, pk=pk)

        serializer = StudentSerializer(
            student,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    # DELETE: Delete a student
    def delete(self, request, pk):

        student = get_object_or_404(Student, pk=pk)

        student.delete()

        return Response(
            {"message": "Student deleted successfully"},
            status=status.HTTP_200_OK
        )
class StudentNameListAPIView(APIView):
    
    def get(self, request):

        students = Student.objects.all()

        serializer = StudentNameSerializer(
            students,
            many=True
        )

        return Response(serializer.data)