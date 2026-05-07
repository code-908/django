from django.shortcuts import render

# Create your views here.


from django.http import HttpResponse

def magliwmat(request):
    return HttpResponse('Insanlar magliwmati')