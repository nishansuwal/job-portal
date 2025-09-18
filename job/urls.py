from django.contrib import admin
from django.urls import path
from job import views

urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('create/', views.create_job, name='create_job'),
]