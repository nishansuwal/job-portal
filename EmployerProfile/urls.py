from django.contrib import admin
from django.urls import path
from EmployerProfile import views

urlpatterns = [
    # path('employer_profile', views.get_EmployerProfile, name='get_EmployerProfile'),
    path('', views.EmployerProfileView.as_view()),
    path('<int:pk>/',views.EmployerProfileView.as_view()),  # GET one / PUT / PATCH / DELETE

]