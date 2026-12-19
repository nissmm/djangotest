from django.db import models

class Studio(models.Model):
    name = models.CharField(max_length=250)
    
    def __str__(self):
        return self.name

class Genres(models.Model):
    name = models.CharField(max_length=250)

    def __str__(self):
        return self.name

class Anime(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=200)
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE)
    genre = models.ForeignKey(Genres, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name}, {self.studio}, {self.genre}"

