from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def ansat(request):
    return HttpResponse('8000 metrdegi en ansat taw')