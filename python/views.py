from django.shortcuts import render

# Create your views here.


from django.http import HttpResponse

def vscode(request):
    return HttpResponse('Main.py ')