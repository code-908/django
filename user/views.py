from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def go(request):
    return HttpResponse('Djangoga xush kelibsiz')