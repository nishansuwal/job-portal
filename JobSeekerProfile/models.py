from django.db import models

# Create your models here.
class JobSeekerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    resume = models.FileField(upload_to='resumes/')
    skills = models.TextField()
    experience = models.TextField(blank=True)
    location = models.CharField(max_length=255)
