from django.urls import path
from .views import magliwmat
urlpatterns = [
    path('',magliwmat)
]