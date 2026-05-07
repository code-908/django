from django.urls import path
from .views import tosiq
urlpatterns = [
    path('',tosiq)
]