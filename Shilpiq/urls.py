from django.urls import path
from .views import qalpaq
urlpatterns = [
    path('',qalpaq)
]