from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def kia(request):
    return HttpResponse('Tabriklaselar boladi men 18 yoshimda ozimga kia k5 sovga qildim')