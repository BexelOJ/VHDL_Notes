from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return JsonResponse({"message": "Hello from Django!"})
	
urlpatterns = [
	path('', home),  # optional home page
    path('admin/', admin.site.urls),
    path('login/', include('user_api.urls'))
]