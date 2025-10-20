from django.urls import path
from .views import show_students

urlpatterns = [
    path('students/',show_students),
]

