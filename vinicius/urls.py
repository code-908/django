from django.urls import path
from .views import vini
urlpatterns = [
    path('',vini)
]