from django.urls import path
from .views import samanbay
urlpatterns = [
    path('',samanbay)
]