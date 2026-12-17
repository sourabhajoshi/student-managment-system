from django.db import models


class Student(models.Model):

    # Gender Choices
    class Gender(models.TextChoices):
        MALE = "MALE", "Male"
        FEMALE = "FEMALE", "Female"
        OTHER = "OTHER", "Other"

    # Course Choices
    class Course(models.TextChoices):
        BSC = "BSC", "Bachelor of Science"
        BCA = "BCA", "Bachelor of Computer Application"
        BCOM = "BCOM", "Bachelor of Commerce"
        BA = "BA", "Bachelor of Arts"
        BE = "BE", "Bachelor of Engineering"
        MSC = "MSC", "Master of Science"
        MCA = "MCA", "Master of Computer Application"
        MCOM = "MCOM", "Master of Commerce"
        MA = "MA", "Master of Arts"
        MTECH = "MTECH", "Master of Technology"

    # Student Details
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=10, unique=True)
    date_of_birth = models.DateField()

    # Gender Field
    gender = models.CharField(
        max_length=15,
        choices=Gender.choices
    )

    # Course Field
    course = models.CharField(
        max_length=10,
        choices=Course.choices
    )
    
    admission_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f'{self.first_name} - {self.last_name}'
