from django.shortcuts import render,HttpResponse
from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view
from students.models import Students
from .serializers import StudentSerializer
from rest_framework import status

# Create your views here.
@api_view(['GET','POST'])
def show_students(request):
    if request.method=="GET":
        student=Students.objects.all()
        serializer=StudentSerializer(student,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    elif request.method=="POST":
        student=StudentSerializer(data=request.data)
        if student.is_valid():
            student.save()
            return Response(student.data,status=status.HTTP_201_CREATED)
        return Response(student.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET','PUT','DELETE'])
def view_student(request,pk):
    try:
        student=Students.objects.get(pk=pk)
    except student.DoesNotExist:
        return Response({"error":"Student Not Found"},status=status.HTTP_404_NOT_FOUND)
    
    if request.method=="GET":
        serializer=StudentSerializer(student)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    elif request.method=="PUT":
         serializer=StudentSerializer(student,data=request.data)
         if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method=="DELETE":
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



