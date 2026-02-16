from django.urls import path
from . import views

urlpatterns = [
    path("list/", views.list_patients, name="list_patients"),   # GET
    path("add/", views.add_patient, name="add_patient"),        # POST
]
