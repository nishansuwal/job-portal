from rest_framework import serializers
from EmployerProfile.models import EmployerProfile
# from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
User = get_user_model()



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']

class EmployerProfileSerializer(serializers.ModelSerializer):
    # Expanded user info, no input expected
    user = UserSerializer(read_only=True)    #to show user details in employer profile

    class Meta:
        model = EmployerProfile
        fields = ['id', 'user', 'company_name', 'company_website', 'description', 'location']

        # fields = "__all__"

        # exclude = ['location']