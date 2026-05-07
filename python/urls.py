from django.urls import path
from .views import vscode
urlpatterns = [
    path('',vscode)
]