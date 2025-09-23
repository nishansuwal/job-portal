from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from EmployerProfile.models import EmployerProfile
from EmployerProfile.serializers import EmployerProfileSerializer
from rest_framework.permissions import IsAuthenticated, IsAdminUser

# Create your views here.
@api_view()
def get_EmployerProfile(request):
    queryset = EmployerProfile.objects.all()
    serializers = EmployerProfileSerializer(queryset, many=True) 

    return Response({
        "data" :serializers.data
    })

class EmployerProfileView(APIView):
    # get the permissions based on request method
    # def get_permissions(self):
    #     if self.request.method == 'GET':
    #         return [IsAdminUser()]
    #     return [IsAuthenticated()]


    def get(self, request, format=None):
        # EmployerProfile.objects.filter(user__isnull=True).delete()
        # print(request.user.role)
        # Only admin can see all profiles, others can see only their own profile
        if request.user.is_staff:
            queryset = EmployerProfile.objects.all()
        else:
            queryset = EmployerProfile.objects.filter(user=request.user)
        # queryset = EmployerProfile.objects.all()
        serializer = EmployerProfileSerializer(queryset, many=True)
        return Response({
            "data": serializer.data
        })
    
    def post(self, request, format=None):
        user = request.user
        if EmployerProfile.objects.filter(user=user).exists():
            return Response({
                "error": "Employer profile already exists for this user"
            }, status=400)
        data = request.data
        serializer = EmployerProfileSerializer(data=data)
        if serializer.is_valid():
            serializer.save(user = request.user)  # Associate the profile with the logged-in user
            return Response({
                "message": "Employer profile created successfully",
                "data": serializer.data
            }, status=201)
        return Response({
            "errors": serializer.errors
        }, status=400) 
    
    def put(self, request, pk, format=None):
        try:
            employer_profile = EmployerProfile.objects.get(pk=pk)
        except EmployerProfile.DoesNotExist:
            return Response({
                "error": "Employer profile not found"
            }, status=404)
        
        serializer = EmployerProfileSerializer(employer_profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Employer profile updated successfully",
                "data": serializer.data
            })
        return Response({
            "errors": serializer.errors
        }, status=400)
    
    def delete(self, request, pk, format=None):
        try:
            employer_profile = EmployerProfile.objects.get(pk=pk)
        except EmployerProfile.DoesNotExist:
            return Response({
                "error": "Employer profile not found"
            }, status=404)
        
        employer_profile.delete()
        return Response({
            "message": "Employer profile deleted successfully"
        }, status=204)




