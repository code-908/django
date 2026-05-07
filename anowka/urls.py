from django.urls import path
from .views import kia
urlpatterns = [
    path('',kia)
]