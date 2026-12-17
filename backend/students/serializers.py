from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Student
        
        # fields required for API
        fields = [
            'id',
            'first_name',
            'last_name',
            'email',
            'mobile_number',
            'date_of_birth',
            'gender',
            'course',
            'admission_date',
            'is_active',
            'created_at',
            'updated_at'
        ]
        
        # Don't updated these using API
        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]
    
    # Field level validation
    def validate_mobile_number(self, val):
        value = val.strip()
        
        if not value.isdigit() or not 10 == len(value):
            raise serializers.ValidationError(
                'Mobile number must contain 10 digits'
            )
        
        return value
    
    # Object level validation
    def validate(self, attrs):
        date_of_birth = attrs.get('date_of_birth')
        admission_date = attrs.get('admission_date')
        
        if date_of_birth and admission_date:
            if date_of_birth > admission_date:
                raise serializers.ValidationError({
                    'admission_date': (
                        'Admission date can not be before date of birth'
                    )
                })
                
        return attrs