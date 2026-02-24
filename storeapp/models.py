from django.db import models

# Create your models here.
class product(models.Model):
    productname = models.CharField(max_length=50)
    quantity = models.IntegerField()
    price = models.IntegerField()
    description = models.TextField()
