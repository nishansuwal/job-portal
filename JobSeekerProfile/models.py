from django.db import models
from django.contrib.auth import get_user_model
from .validators import validate_resume_file, validate_image_file

User = get_user_model()

# Create your models here.
class JobSeekerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    resume = models.FileField(upload_to='resumes/', validators=[validate_resume_file])
    skills = models.TextField()
    experience = models.TextField(blank=True)
    location = models.CharField(max_length=255)
       
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True, validators=[validate_image_file])

    def __str__(self):
        return self.full_name
