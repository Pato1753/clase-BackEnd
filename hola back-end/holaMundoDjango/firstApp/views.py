from django.shortcuts import render
from django.http import HttpResponse
import datetime
# Create your views here.

def display(request):
    return HttpResponse("<h1>Hola mundo</h1>")

def displeayDataTime(request):
    dt = datetime.datetime.now()
    s = f"<b>Fecha y hora Actual: {str(dt)}</b>"
    return HttpResponse(s)
