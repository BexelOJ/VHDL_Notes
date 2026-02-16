from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Aushadha Jnapaka!")

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('patient/', include('user_api.urls')),  # <-- important: /patient/ prefix
]
