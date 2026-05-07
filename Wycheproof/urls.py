from django.urls import path
from .views import kishi
urlpatterns = [
    path('',kishi)
]