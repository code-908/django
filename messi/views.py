from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def uri(request):
    return HttpResponse('8 karra oltin top ogrisi')