from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import Topic,Lesson,Progress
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
    if request.user.is_authenticated:
        completed_id = set(
            Progress.objects.filter(
                user=request.user,
                lesson__topic = topic
            ).values_list("lesson_id",flat=True)
        )
        done = len(completed_id)
        total =lessons.count()
        percent = round(done / total * 100) if total > 0 else 0
        return render(request, 'learning/topic_details.html', {"topic":topic, "lessons": lessons, "percent":percent, "done":done, "total":total})
    else:
        return render(request, 'learning/topic_details.html', {"topic":topic, "lessons": lessons})
@login_required
def lesson_details(request,topic_slug,lesson_slug):
    lesson = get_object_or_404(Lesson,topic__slug=topic_slug,lesson_slug=lesson_slug)
    completed = False
    if request.user.is_authenticated:
        completed = Progress.objects.filter(user=request.user,lesson=lesson).exists()
    return render(request,'learning/lesson_details.html',{'lesson':lesson,'completed':completed})

@login_required
@require_POST
def lesson_complete(request,topic_slug,lesson_slug):
    lesson = get_object_or_404(Lesson,topic__slug = topic_slug,lesson_slug=lesson_slug)
    Progress.objects.get_or_create(user=request.user,lesson=lesson)
    return redirect("lesson_details",topic_slug=topic_slug,lesson_slug=lesson_slug)