from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def secondDispley(request):
    return HttpResponse("<h1>Este es el segundo displey de la segunda aplicaion</h1>")
