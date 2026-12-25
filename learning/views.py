from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to CodeNest")

def about(request):
    return HttpResponse("Lets look into what our platform provide")

def topics(request):
    return HttpResponse("Topics Are:")