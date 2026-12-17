from django.db import models

class Studio(models.Model):
    name = models.CharField(max_length=250)

class Genres(models.Model):
    name = models.CharField(max_length=250)

class Anime(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=200)
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE)
    genre = models.ForeignKey(Genres, on_delete=models.CASCADE)

