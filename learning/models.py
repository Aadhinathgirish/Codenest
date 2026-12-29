from django.db import models

class Topic(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    slug = models.SlugField(unique=True)
    position = models.PositiveIntegerField()

    def __str__(self):
       return self.name

class Lesson(models.Model):
    name = models.CharField(max_length=200)
    content = models.TextField()
    position = models.PositiveIntegerField()
    topic = models.ForeignKey(Topic,on_delete=models.CASCADE,related_name="lessons")

    def __str__(self):
        return self.name