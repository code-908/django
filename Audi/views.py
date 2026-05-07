from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def l(request):
    return HttpResponse('Kalotka')