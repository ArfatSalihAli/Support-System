from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    USER_TYPE_CHOICES = [
    ('client', 'client'),
    ('support', 'support'),
    #('admin', 'admin'),
    
]
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='client')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email
