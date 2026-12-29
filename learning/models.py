from django.db import models

class Topic(models.Model):
    name = models.CharField(max_length=200)
    descrption = models.TextField()
    slug = models.SlugField()
    position = models.IntegerField()

    def __str__(self):
        return self.name

class Lesson(models.Model):
    name = models.CharField(max_length=200)
    content = models.TextField()
    position = models.IntegerField()
    topic_id = models.ForeignKey(Topic,on_delete=models.CASCADE)

    def __str__(self):
        return self.name