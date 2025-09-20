from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

# Create your models here.
class EmployerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=False)
    company_name = models.CharField(max_length=255)
    company_website = models.URLField(blank=True)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=255, blank=True)
    
    def __str__(self):
        return self.company_name