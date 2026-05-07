from django.shortcuts import render

# Create your views here.


from django.http import HttpResponse

def olim(request):
    return HttpResponse('100 adamnan 10 tiri qaytqan ')