from django.urls import path
from .views import junior
urlpatterns = [
    path('',junior)
]