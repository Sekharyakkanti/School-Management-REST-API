from django.urls import path

from .views import (
    SchoolListCreateAPIView,
    SchoolDetailAPIView,
    StudentListCreateAPIView,
    StudentDetailAPIView,
    StudentNameListAPIView
)

urlpatterns = [

    # School APIs
    path('schools/', SchoolListCreateAPIView.as_view()),
    path('schools/<int:pk>/', SchoolDetailAPIView.as_view()),

    # Student CRUD APIs
    path('students/', StudentListCreateAPIView.as_view()),
    path('students/<int:pk>/', StudentDetailAPIView.as_view()),

    # Student ID and Name API
    path('student-names/', StudentNameListAPIView.as_view()),
]