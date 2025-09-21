# HABLUU/models.py

from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Mission(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title


class StudyTip(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tip_text = models.CharField(max_length=255)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.tip_text} - {self.user.username}"
    

# HABLUU/models.py



class MoodEntry(models.Model):
    mood = models.CharField(max_length=255)
    timestamp = models.DateTimeField(default=timezone.now)
    def __str__(self):
        return f"{self.timestamp} — {self.mood}"
