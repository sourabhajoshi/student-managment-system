from django.shortcuts import render
from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer

# Create your views here.
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    filterset_fields = [
        'course',
        'gender',
        'is_active',
        'admission_date'
    ]
    
    search_fields = [
        'first_name',
        'last_name',
        'email',
        'mobile_number'
    ]

    # this is default ordering, we can order using any other fields
    ordering = ['-created_at']