from django.shortcuts import render

# Create your views here.


from django.http import HttpResponse

def kulgi(request):
    return HttpResponse('Sal ulken ')