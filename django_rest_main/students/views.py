from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
# from rest_framework.response import 

# Create your views here.
def show_students(request):
    students={'id':1,'name':'kesavan'}
    return JsonResponse(students)

