from django.contrib import admin
from .models import Student

# Register your models here.
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    
    list_display = (
        'id', 
        'first_name',
        'last_name',
        'email',
        'mobile_number',
        'gender',
        'course',
        'is_active'
    )
    
    search_fields = (
        'first_name',
        'last_name',
        'email',
        'mobile'
    )
    
    list_filter = (
        'course',
        'gender',
        'is_active'
    )