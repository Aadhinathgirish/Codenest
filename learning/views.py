from django.shortcuts import render,get_object_or_404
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

def topic_details(request,topic_slug):
    topic = get_object_or_404(Topic,slug=topic_slug)
    lessons = topic.lessons.all()
    return render(request, 'learning/topic_details.html', {"topic":topic, "lessons": lessons})

def lesson_details(request,topic_slug,lesson_slug):
    lesson = get_object_or_404(Lesson,topic__slug=topic_slug,lesson_slug=lesson_slug)
    return render(request,'learning/lesson_details.html',{'lesson':lesson})