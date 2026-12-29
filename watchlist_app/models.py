from django.db import models

# Create your models here.


class StreamPlatform(models.Model):
    name = models.CharField(max_length=20)
    about = models.CharField(max_length=200)
    website = models.URLField(max_length=100)

    def __str__(self):
        return self.name


class WatchList(models.Model):
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=200)
    active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)

    # This function below returns the name of the item(movie/series) in the terminal
    # Like we did in Max's course
    def __str__(self):
        return self.title
