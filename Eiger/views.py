from django.shortcuts import render

# Create your views here.


from django.http import HttpResponse

def North(request):
    return HttpResponse('Muz va qor xavfi katta ')