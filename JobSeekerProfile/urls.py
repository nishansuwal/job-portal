from django.contrib import admin
from django.urls import path
from JobSeekerProfile import views

urlpatterns = [
    # path('employer_profile', views.get_EmployerProfile, name='get_EmployerProfile'),
    path('', views.JobSeekerProfileViews.as_view()),
    path('<int:pk>/',views.JobSeekerProfileViews.as_view()),  # GET one / PUT / PATCH / DELETE

]