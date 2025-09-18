from rest_framework import serializers
from .models import User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import authenticate


# Serializer for User login which includes user details in the token response
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'bio', 'avatar', 'resume']

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)    #validation for password can be added here 

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'role', 'bio', 'avatar', 'resume']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password'],
            role=validated_data.get('role'),
            bio=validated_data.get('bio', ''),
            avatar=validated_data.get('avatar', None),
            resume=validated_data.get('resume', None),
        )
        return user


#check user authentication by username and password
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        user = self.user
        if not user.is_active:
            raise serializers.ValidationError('User account is disabled.')
        data['user'] = UserSerializer(self.user).data
        return data

# check user authentication by email and password   
# class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    # username_field = User.EMAIL_FIELD  # This tells Simple JWT to look for 'email'

    # def validate(self, attrs):
    #     print("Login input received:", attrs)
    #     email = attrs.get("email")
    #     password = attrs.get("password")

    #     # Authenticate using email
    #     user = authenticate(request=self.context.get('request'), email=email, password=password)

    #     if not user:
    #         raise serializers.ValidationError("Invalid email or password.")

    #     if not user.is_active:
    #         raise serializers.ValidationError("User account is disabled.")

    #     self.user = user

    #     data = super().validate({
    #         self.username_field: email,
    #         "password": password
    #     })

    #     data["user"] = UserSerializer(user).data
    #     return data