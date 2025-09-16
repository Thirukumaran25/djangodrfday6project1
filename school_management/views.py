from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import School, Student, Teacher, Subject
from .serializers import SchoolSerializer, StudentSerializer, TeacherSerializer, SubjectSerializer


def index_view(request):
    """
    Renders the main page with a list of schools, teachers, and students.
    """
    schools = School.objects.all()
    teachers = Teacher.objects.all().prefetch_related('subjects')
    students = Student.objects.all().select_related('school')
    
    context = {
        'schools': schools,
        'teachers': teachers,
        'students': students,
    }
    return render(request, 'index.html', context)


class SchoolListCreateAPIView(generics.ListCreateAPIView):
    queryset = School.objects.all()
    serializer_class = SchoolSerializer

class StudentListCreateAPIView(generics.ListCreateAPIView):
    queryset = Student.objects.select_related('school')
    serializer_class = StudentSerializer

class TeacherListCreateAPIView(generics.ListCreateAPIView):
    queryset = Teacher.objects.prefetch_related('subjects')
    serializer_class = TeacherSerializer