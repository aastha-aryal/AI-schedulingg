from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse


def root_view(request):
    return JsonResponse({
        "status": "running",
        "message": "Welcome to the API server",
        "endpoints": {
            "admin": "/admin/",
            "api": "/api/",
            "health": "/api/health/",
            "register": "/api/accounts/register/",
            "login": "/api/accounts/login/",
            "chat": "/api/chat/",
            "scheduling": "/api/scheduling/"
        }
    })

def health_check(request):
    return JsonResponse({
        "status": "success",
        "message": "AI Scheduling Backend is running"
    })

urlpatterns = [
    path('', root_view, name='root'),
    path('api/', root_view, name='api_root'),
    path('admin/', admin.site.urls),
    path('api/health/', health_check, name='health_check'),
    path('api/accounts/', include('accounts.urls')),
    path('api/chat/', include('chatbot.urls')),
    path('api/scheduling/', include('scheduling.urls')),
]