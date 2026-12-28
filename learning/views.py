from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    context = {
        "page_title": "Home Page"
    }
    return render(request, "learning/home.html", context)

def about(request):
    return render(request, "learning/about.html")

def topics(request):
    context = {"topics" :['DSA','PYTHON','OOPS','JAVA'],
               "page_title" : "Topics"
    }
    return render(request, "learning/topics.html", context)