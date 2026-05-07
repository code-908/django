from django.urls import path
from .views import esap
urlpatterns = [
    path('',esap)
]