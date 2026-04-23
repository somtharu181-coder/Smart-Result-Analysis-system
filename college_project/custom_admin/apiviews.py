from rest_framework.views import APIView
from rest_framework.response import Response
from .models import SchoolClass
from .serializer import SchoolClassSerializer
from .serializer import StudentSerializer
from .serializer import MarksUploadSerializer
from .serializer import LoginSerializer


# creating/handling  api (class based api) the given are CBA (class based api ) not he FBA (function based api eg @api_view(['POST']))

#  api for the managing school class
class SchoolClassAPI(APIView):

    def get(self, request):
        data = SchoolClass.objects.all()
        serializer = SchoolClassSerializer(data, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SchoolClassSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

# api of the student filter 
from .models import Student

class StudentAPI(APIView):

    def get(self, request):
        students = Student.objects.all()

        class_id = request.GET.get('class')
        if class_id:
            students = students.filter(school_class_id=class_id)

        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

# api for the marks upload 

class MarksUploadAPI(APIView):

    def post(self, request):
        serializer = MarksUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "Uploaded successfully"})

# api for login
from django.contrib.auth import login
from rest_framework.authtoken.models import Token

class LoginAPI(APIView):

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data['user']
        token, _ = Token.objects.get_or_create(user=user)

        return Response({
            "token": token.key,
            "user": user.username
        })

# creating api for logout
from rest_framework.authtoken.models import Token

class LogoutAPI(APIView):

    def post(self, request):
        request.user.auth_token.delete()
        return Response({"message": "Logged out"})