from django.urls import path, include
from rest_framework.routers import DefaultRouter
from django.http import JsonResponse
from .views import StudentViewSet

# DRF router
router = DefaultRouter()
router.register(r'students', StudentViewSet, basename='student')

# Health check view
def health_check(request):
    return JsonResponse({"status": "ok"})

urlpatterns = [
    path('', include(router.urls)),
    path('health/', health_check),  
]
