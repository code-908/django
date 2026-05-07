from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def h(request):
    return HttpResponse('Tezlik')