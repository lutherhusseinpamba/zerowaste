from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

class BuyerProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.company_name
