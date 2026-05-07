from django.urls import path
from .views import elektr
urlpatterns = [
    path('',elektr)
]