from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_intake_time, name='add_intake_time'),
    path('list/', views.list_intake_times, name='list_intake_times'),
]
