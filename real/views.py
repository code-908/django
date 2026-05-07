from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def madrid(request):
    return HttpResponse('15 ucl ')