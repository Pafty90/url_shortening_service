from django.db import models

# Create your models here.
class Url(models.Model):
    url = models.URLField(max_length=300)
    shortCode = models.CharField(max_length=10)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)
    accessCount = models.PositiveIntegerField(default=0)
