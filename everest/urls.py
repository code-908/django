from django.urls import path
from .views import ansat
urlpatterns = [
    path('',ansat)
]