from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    gender_display = serializers.CharField(source='get_gender_display', read_only=True)

    class Meta:
        model = Student
        fields = [
            'id', 'first_name', 'last_name', 'email', 'age',
            'gender', 'gender_display', 'address',
            'enrollment_date', 'is_active'
        ]
        read_only_fields = ['id', 'enrollment_date', 'gender_display']

    def validate_email(self, value):
        """Ensure email is unique (case-insensitive)."""
        qs = Student.objects.filter(email__iexact=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("A student with this email already exists.")
        return value
