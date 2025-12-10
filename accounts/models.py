from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings


class User(AbstractUser):
    ROLE_CHOICES = (
        ('producer', 'Producer'),
        ('buyer', 'Buyer'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)



