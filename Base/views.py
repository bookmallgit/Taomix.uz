from django.shortcuts import render
from django.http import HttpResponse

from .models import Narsalar

def home(request):
    return HttpResponse("Hello, World!");

def index(request):
    narsalar = Narsalar.objects.all()
    return render(request, "index.html", {"narsalar": narsalar})
