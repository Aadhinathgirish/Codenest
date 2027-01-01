from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("topics/",views.topics, name="topics"),
    path("topics/<slug:topic_slug>/",views.topic_details,name="topic_details"),
    path("topics/<slug:topic_slug>/<slug:lesson_slug>/",views.lesson_details,name='lesson_details'),
    path("topics/<slug:topic_slug>/<slug:lesson_slug>/completed",views.lesson_complete,name='lesson_complete'),
]