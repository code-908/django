from django.urls import path
from .views import uri
urlpatterns = [
    path('',uri)
]