
from rest_framework import serializers
import re
from custom_admin.models import Student
from custom_admin.models import ResultMarks
from custom_admin.models import Recommendation
from custom_admin.models import ReportPdf


# creating the serializer for the searching the string 
class StudentSearchSerializer(serializers.Serializer):
    query = serializers.CharField()

    def validate_query(self, value):
        value = value.strip()

        if len(value) < 2:
            raise serializers.ValidationError("Search query too short")

        # allow only letters, numbers, spaces (safe input)
        if not re.match(r'^[a-zA-Z0-9\s]+$', value):
            raise serializers.ValidationError("Invalid characters in search query")

        return value


# creating serializer that get the detail of the students from the database
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = [
            "name",
            "roll_no",
            "school_class",
        ]



# creat the serializer that get the detail of result of the particular student
class ResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResultMarks
        fields = [
            "subject",
            "marks_obtained",
            "term",
        ]


# create the serializer that get the recomendation created by ai and saved in the database
class RecommendationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recommendation
        fields = [
            "subject",
            "message",
        ]

# create the serializr that get the pdf that is stored in the database
class PdfSerializer(serializers.ModelSerializer):
    download_url = serializers.SerializerMethodField()

    class Meta:
        model = ReportPdf
        fields = [
            "file",
            "download_url"
        ]

    def get_download_url(self, obj):
        request = self.context.get("request")
        if obj.file and request:
            return request.build_absolute_uri(obj.file.url)
        return None
    


# create the serializer that display all the result to the user 
class StudentResultResponseSerializer(serializers.Serializer):
    student = StudentSerializer()
    results = ResultSerializer(many=True)
    recommendations = RecommendationSerializer(many=True)
    pdf = PdfSerializer()

