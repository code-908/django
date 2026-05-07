from django.urls import path
from .views import qotil
urlpatterns = [
    path('',qotil)
]