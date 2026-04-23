from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import SchoolClass
from .models import Student
import pandas as pd

# Now the below section refers to the serializer section for various operation 

# serializer that authenticate the user/admin
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, data):
        user = authenticate(
            username=data['username'],
            password=data['password']
        )

        if not user:
            raise serializers.ValidationError("Invalid username or password")

        if not user.is_active:
            raise serializers.ValidationError("User is inactive")

        data['user'] = user
        return data

# creating serializer for addin class
class SchoolClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolClass
        fields = ['id', 'name']

    def validate_name(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError("Class name too short")

        if SchoolClass.objects.filter(name=value).exists():
            raise serializers.ValidationError("Class already exists")

        return value

# student serializer that help to view the student data with filter

from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

    def validate_parent_contact(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("Contact must be numeric")

        if len(value) != 10:
            raise serializers.ValidationError("Contact must be 10 digits")

        return value
    
# serializer for view student (used for query filtering )
class StudentFilterSerializer(serializers.Serializer):
    school_class = serializers.IntegerField(required=False)
    min_percentage = serializers.FloatField(required=False)
    max_percentage = serializers.FloatField(required=False)
    gender = serializers.CharField(required=False)
    min_age = serializers.IntegerField(required=False)
    max_age = serializers.IntegerField(required=False)

# serializer for uploading marks file and saving the data in database not the actual file 
from .models import (
    Student,
    Subject,
    Term,
    ResultMarks,
    SchoolClass
)

class MarksUploadSerializer(serializers.Serializer):
    file = serializers.FileField()

    def validate_file(self, file):
        if not file.name.endswith(('.xlsx', '.xls')):
            raise serializers.ValidationError("Only Excel allowed")
        return file

    def create(self, validated_data):
        df = pd.read_excel(validated_data['file'])

        errors = []

        for i, row in df.iterrows():
            try:
                student = Student.objects.get(roll_no=row['roll'])
                subject = Subject.objects.get(name=row['subject'])
                term = Term.objects.get(name=row['term'])

                marks = float(row['marks'])

                if marks < 0 or marks > subject.full_mark:
                    raise ValueError("Invalid marks")

                ResultMarks.objects.update_or_create(
                    student=student,
                    subject=subject,
                    term=term,
                    defaults={'marks_obtained': marks}
                )

            except Exception as e:
                errors.append(f"Row {i+1}: {str(e)}")

        if errors:
            raise serializers.ValidationError(errors)

        return {"status": "uploaded"}

#  serializer for setting

class SettingsSerializer(serializers.Serializer):
    action = serializers.ChoiceField(choices=['logout'])

