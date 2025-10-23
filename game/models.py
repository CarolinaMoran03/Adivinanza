from django.db import models

# Create your models here.
# game/models.py
from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Word(models.Model):
    category = models.ForeignKey(Category, related_name='words', on_delete=models.CASCADE)
    text = models.CharField(max_length=100)
    hint = models.TextField(blank=True)

    def __str__(self):
        return f"{self.text} ({self.category.name})"

class Score(models.Model):
    user = models.ForeignKey(User, related_name='scores', on_delete=models.CASCADE)
    points = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.user.username} - {self.points} ptos"
