from django.shortcuts import render
from django.http import JsonResponse
# Create your views here.
from rest_framework import viewsets, filters
from .models import Student
from .serializers import StudentSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().order_by('-enrollment_date')
    serializer_class = StudentSerializer

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['first_name', 'last_name', 'email', 'gender', 'address']
    ordering_fields = ['enrollment_date', 'age', 'first_name']

def health_check(request):
    return JsonResponse({"status": "ok"})