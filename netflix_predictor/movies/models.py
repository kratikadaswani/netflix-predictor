# movies/models.py

from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=200)
    runtime = models.IntegerField(null=True, blank=True)
    genres = models.CharField(max_length=300)
    release_year = models.IntegerField(null=True, blank=True)
    language = models.CharField(max_length=100)
    provider = models.CharField(max_length=50)
    rating = models.FloatField(null=True, blank=True)  # Keep this!

