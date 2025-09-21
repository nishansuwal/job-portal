from rest_framework import serializers
from .models import JobSeekerProfile
from django.contrib.auth import get_user_model
User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']


class JobSeekerProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
        # Expanded user info, no input expected
        
    class Meta:
        model = JobSeekerProfile
        fields = [
            'id', 'user', 'full_name', 'resume', 'skills',
            'experience', 'location', 'profile_image'
        ]
        read_only_fields = ['user']  # Authenticated user will be assigned automatically
        extra_kwargs = {
            'resume': {'required': True},
            'full_name': {'required': True},
            'skills': {'required': True},
            'location': {'required': True},
        }

