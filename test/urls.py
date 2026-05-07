from django.urls import path
from .views import testbot
urlpatterns = [
    path('',testbot)
]