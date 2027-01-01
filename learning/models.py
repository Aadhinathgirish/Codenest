from django.db import models
from django.conf import settings

class Topic(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    slug = models.SlugField(unique=True)
    position = models.PositiveIntegerField()

    class Meta:
        ordering = ["position"]

    def __str__(self):
       return self.name

class Lesson(models.Model):
    name = models.CharField(max_length=200)
    content = models.TextField()
    position = models.PositiveIntegerField()
    slug = models.SlugField()
    topic = models.ForeignKey(Topic,on_delete=models.CASCADE,related_name="lessons")
    prerequisites = models.ManyToManyField("self",symmetrical=False,blank=True,related_name="unlocks")

    class Meta:
        ordering = ["topic__position","position"]
        constraints = [
            models.UniqueConstraint(
                fields=['slug','topic'],
                name='lesson_slug'
            )
        ]
    def __str__(self):
        return self.name

class Progress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name = "user_progress")
    lesson= models.ForeignKey(Lesson,on_delete=models.SET_NULL, null = True ,related_name='lesson_completed')
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints =[
            models.UniqueConstraint(
                fields=['user','lesson'],
                name = 'user_lesson',
            )
        ]

    def __str__(self):
        return f"{self.user} - {self.lesson} ({self.completed_at})"