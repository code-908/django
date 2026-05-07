from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def shazam(request):
    return HttpResponse('Uzum market versiyasi')