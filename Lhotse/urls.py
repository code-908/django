from django.urls import path
from .views import tik
urlpatterns = [
    path('',tik)
]