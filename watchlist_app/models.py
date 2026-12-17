from django.db import models

# Create your models here.


class Movie(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=200)
    active = models.BooleanField(default=True)

    # This function below returns the name of the movie in the terminal
    # Like we did in Max's course
    def __str__(self):
        return self.name
