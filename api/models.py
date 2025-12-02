from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.hashers import make_password
from django.conf import settings

# Create your models here.
class User(AbstractUser) :
    age = models.IntegerField()
    name = models.CharField(max_length=100)
    password = models.CharField(max_length=128, default='12345')
    email = models.EmailField(blank = True, null = True)
    username = models.CharField(max_length=12, unique=True)

    def set_password(self, raw_password):
        self.password = make_password(raw_password)


    def __str__(self):
        return self.name
    

class Event(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField()
    date = models.DateTimeField()
    location = models.CharField(max_length=50)
    organizer = models.ForeignKey(User, on_delete=models.CASCADE,related_name='organized_events')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    

class EventRegistration(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='registrations')
    event = models.ForeignKey('Event', on_delete=models.CASCADE, related_name='registrations')
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'event'], name='unique_user_event_registration')
        ]
        ordering = ['-registered_at']

    def __str__(self):
        return f"{self.user.username} -> {self.event.title}"