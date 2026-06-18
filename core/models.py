from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('Volunteer', 'Volunteer'),
        ('Client', 'Client'),
        ('Admin', 'Admin'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Client')
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    avatar_url = models.URLField(blank=True, null=True)
    total_hours = models.PositiveIntegerField(default=0)
    rank_title = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.username

class HelpRequest(models.Model):
    CATEGORY_CHOICES = (
        ('Food', 'Food'),
        ('Medicine', 'Medicine'),
        ('Cleaning', 'Cleaning'),
        ('Financial', 'Financial'),
        ('Other', 'Other'),
    )
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Review', 'Review'),
        ('Process', 'Process'),
        ('Completed', 'Completed'),
        ('Rejected', 'Rejected'),
    )
    client = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='help_requests')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    address = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category} - {self.client.username}"

class VolunteerTask(models.Model):
    STATUS_CHOICES = (
        ('Scheduled', 'Scheduled'),
        ('In-Progress', 'In-Progress'),
        ('Completed', 'Completed'),
    )
    title = models.CharField(max_length=200)
    date = models.DateField()
    time = models.TimeField()
    duration = models.IntegerField(help_text="Duration in hours")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Scheduled')
    assigned_volunteer = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks')

    def __str__(self):
        return self.title

class VolunteerApplication(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    )
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='applications')
    skills = models.CharField(max_length=255)
    motivation_reason = models.TextField()
    has_personal_car = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"App: {self.user.username}"
