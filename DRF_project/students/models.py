from django.db import models

class Student(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
        ('NA', 'Not Attended'),
    ]

    first_name = models.CharField(max_length=100)
    last_name  = models.CharField(max_length=100)
    email      = models.EmailField(unique=True)
    age        = models.PositiveIntegerField(null=True, blank=True)
    gender     = models.CharField(max_length=2, choices=GENDER_CHOICES, default='O')
    address    = models.TextField(blank=True, null=True)
    enrollment_date = models.DateField(auto_now_add=True)
    is_active  = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"
    
    class Meta:
        db_table = "student"
