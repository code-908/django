from django.urls import path
from .views import kochki
urlpatterns = [
    path('',kochki)
]