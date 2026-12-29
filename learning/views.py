from django.shortcuts import render
from django.http import HttpResponse
from .models import Topic,Lesson
def home(request):
    context = {
        "page_title": "Home Page"
    }
    return render(request, "learning/home.html", context)

def about(request):
    return render(request, "learning/about.html")

def topics(request):
    topic = Topic.objects.order_by("position")
    context ={"topics": topic}
    return render(request, "learning/topics.html", context)