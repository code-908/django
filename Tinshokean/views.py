from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def ulken(request):
    return HttpResponse('Dunyanin 30 procenti')