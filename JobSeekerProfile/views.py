from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView

from JobSeekerProfile.models import JobSeekerProfile
from JobSeekerProfile.serializers import JobSeekerProfileSerializer
from rest_framework.permissions import IsAuthenticated
# Create your views here.

api_view()
class JobSeekerProfileViews(APIView):
    # permission_classes = [IsAuthenticated]   # Authentication is defined globally in settings.py as default


    def get(self, request, format=None):
        queryset = JobSeekerProfile.objects.all()
        serializer = JobSeekerProfileSerializer(queryset, many=True)
        return Response({
            "data": serializer.data
        })
    
    def post(self, request, format=None):
        data = request.data
        print("Request Data:", data)  # Debugging line to check incoming data
        serializer = JobSeekerProfileSerializer(data=data)
        if serializer.is_valid():
            serializer.save(user = request.user)  # Associate the profile with the logged-in user
            return Response({
                "message": "Job Seeker profile created successfully",
                "data": serializer.data
            }, status=201)
        return Response({
            "errors": serializer.errors
        }, status=400)
    
    def put(self, request, pk, format=None):
        try:
            job_seeker_profile = JobSeekerProfile.objects.get(pk=pk)
        except JobSeekerProfile.DoesNotExist:
            return Response({
                "error": "Job Seeker profile not found"
            }, status=404)
        
        # Ensure the logged-in user is the owner of the profile
        if job_seeker_profile.user != request.user:
            return Response({
                "error": "You do not have permission to edit this profile"
            }, status=403)

             # Clean up old files if new ones are uploaded
        old_resume = job_seeker_profile.resume
        old_image = job_seeker_profile.profile_image

        serializer = JobSeekerProfileSerializer(job_seeker_profile, data=request.data, partial=True)
        if serializer.is_valid():
            # Check if new resume is uploaded
            new_resume = request.FILES.get('resume')
            if new_resume and old_resume and old_resume.name != new_resume.name:
                old_resume.delete(save=False)

            # Check if new image is uploaded
            new_image = request.FILES.get('profile_image')
            if new_image and old_image and old_image.name != new_image.name:
                old_image.delete(save=False)

            serializer.save()

            return Response({
                "message": "Job Seeker profile updated successfully",
                "data": serializer.data
            })
        return Response({
            "errors": serializer.errors
        }, status=400)
    
    def delete(self, request, pk, format=None):
        try:
            job_seeker_profile = JobSeekerProfile.objects.get(pk=pk)
        except JobSeekerProfile.DoesNotExist:
            return Response({
                "error": "Job Seeker profile not found"
            }, status=404)
        
        # Ensure the logged-in user is the owner of the profile
        if job_seeker_profile.user != request.user:
            return Response({
                "error": "You do not have permission to delete this profile"
            }, status=403)
        
        # Delete associated files before deleting the object
        if job_seeker_profile.resume:
            job_seeker_profile.resume.delete(save=False)

        if job_seeker_profile.profile_image:
            job_seeker_profile.profile_image.delete(save=False)

        job_seeker_profile.delete()
        return Response({
            "message": "Job Seeker profile deleted successfully"
        }, status=204)
    

