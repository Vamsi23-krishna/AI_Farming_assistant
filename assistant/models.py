from django.db import models

# Create your models here.
class Farmer(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    soil_type = models.CharField(max_length=50)