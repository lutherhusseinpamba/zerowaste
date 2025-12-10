from django.db import models

from django.conf import settings

WASTE_CATEGORIES = [
    ('plastic', 'Plastic'),
    ('metal', 'Metal'),
    ('paper', 'Paper'),
    ('textile', 'Textile'),
    ('food', 'Food Waste'),
    ('electronics', 'Electronics'),
    ('other', 'Other'),
]

class WasteListing(models.Model):
    producer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    category = models.CharField(max_length=50, choices=WASTE_CATEGORIES)
    title = models.CharField(max_length=200)
    description = models.TextField()
    quantity = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
