from django.urls import path
from .views import shazam
urlpatterns = [
    path('',shazam)
]