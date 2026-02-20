from django.urls import path
from django.http import JsonResponse


def health(request):
    return JsonResponse({"status": "Notification Service Running"})


urlpatterns = [
    path("", health),
]
