from django.db import models
from django.contrib.auth.models import User


class Movie(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    poster = models.ImageField(upload_to='posters/',blank = True,null= True)
    description = models.TextField(null = True)
    release_date = models.DateField()
    actors = models.CharField(max_length=500,null=True)
    rating = models.FloatField(default=0.0)
    category = models.CharField(max_length=500,null=True)
    trailer_link = models.URLField(max_length=300,blank=True, null=True)

    def __str__(self):
        return self.title   