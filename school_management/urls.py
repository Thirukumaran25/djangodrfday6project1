from django.urls import path
from .views import SchoolListCreateAPIView, StudentListCreateAPIView, TeacherListCreateAPIView,index_view

urlpatterns = [
    path('', index_view, name='index'),
    path('schools/', SchoolListCreateAPIView.as_view(), name='school-list'),
    path('students/', StudentListCreateAPIView.as_view(), name='student-list'),
    path('teachers/', TeacherListCreateAPIView.as_view(), name='teacher-list'),
]