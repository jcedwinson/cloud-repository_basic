from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'first_name', 'last_name', 'email',
        'age', 'gender', 'address', 'enrollment_date', 'is_active'
    )
    search_fields = ('first_name', 'last_name', 'email', 'address')
    list_filter = ('gender', 'is_active')
