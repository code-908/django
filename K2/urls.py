from django.urls import path
from .views import olim
urlpatterns = [
    path('',olim)
]