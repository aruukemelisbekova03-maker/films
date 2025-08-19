
from django.db import models
from django.contrib.auth.models import User

class Film(models.Model):
    title = models.CharField(max_length=200)
    genre = models.CharField(max_length=100)
    year = models.IntegerField()
    director = models.CharField(max_length=200)
    rating = models.FloatField()
    opinion = models.TextField()
    added_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def _str_(self):
        return f"{self.title} ({self.year})"
