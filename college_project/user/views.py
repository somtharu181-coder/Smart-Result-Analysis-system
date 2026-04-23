# from django.shortcuts import render
# from django .http import HttpResponse

# # Create your views here.
# def index(request):
#     return render(request,'home/index.html')
# def search(request):
#     if request.method=='POST':
#         value=request.POST.get("symbol")
#         return HttpResponse('this in under developing')
# def admin(request):
#     return render(request,'myadmin/login.html')

from django.db.models import Q
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from custom_admin.models import Student, ResultMarks, Recommendation, ReportPdf
from .serializer import (
    StudentSearchSerializer,
    StudentSerializer,
    ResultSerializer,
    RecommendationSerializer,
    PdfSerializer,
    StudentResultResponseSerializer
)

# creating api view for searching the result by the student
class StudentSearchResultView(APIView):

    def get(self, request):
        # 🔹 1. Validate search input
        search_serializer = StudentSearchSerializer(data=request.GET)
        if not search_serializer.is_valid():
            return Response(search_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        query = search_serializer.validated_data["query"]

        # 🔹 2. Search student (by name or roll_no)
        student = Student.objects.filter(
            Q(name__icontains=query) |
            Q(roll_no__icontains=query)
        ).select_related("school_class").first()

        if not student:
            return Response({"error": "Student not found"}, status=status.HTTP_404_NOT_FOUND)

        # 🔹 3. Fetch related data
        results = ResultMarks.objects.filter(student=student).select_related("subject", "term")
        recommendations = Recommendation.objects.filter(student=student).select_related("subject")
        pdf = ReportPdf.objects.filter(student=student).last()

        # 🔹 4. Serialize data
        response_data = {
            "student": StudentSerializer(student).data,
            "results": ResultSerializer(results, many=True).data,
            "recommendations": RecommendationSerializer(recommendations, many=True).data,
            "pdf": PdfSerializer(pdf, context={"request": request}).data if pdf else None
        }

        # 🔹 5. Final response formatting
        final_serializer = StudentResultResponseSerializer(response_data)

        return Response(final_serializer.data, status=status.HTTP_200_OK)