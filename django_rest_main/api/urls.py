from django.urls import path
from .views import show_students,view_student

urlpatterns = [
    path('students/',show_students),
    path('student/<int:pk>/',view_student)
]

