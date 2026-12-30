from django.contrib import admin

from .models import Topic,Lesson,Progress

admin.site.register(Topic)
admin.site.register(Lesson)
admin.site.register(Progress)