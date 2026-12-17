from django.test import TestCase
from datetime import datetime
from .models import Student
from .serializers import StudentSerializer

# Create your tests here.
class StudentSerializerTestCase(TestCase):
    def setUp(self):
        self.valid_data = {
            'first_name': "joshi",
            'last_name': 'sourabha',
            'email': 'joshi@gmail.com',
            'mobile_number': '9879879878',
            'date_of_birth': '2000-05-10',
            'gender': 'MALE',
            'course': 'BCA',
            'admission_date': '2024-06-01',
            'is_active': True
        }
        
    def test_is_valid_student_data(self):
        serializer = StudentSerializer(data=self.valid_data)
        print("serializer", serializer)
        self.assertTrue(serializer.is_valid())
