from django.db import models

# Create your models here.

class Product(models.Model):

    product_name = models.CharField(max_length=50)

    product_code = models.IntegerField()

    category = models.CharField(max_length=50)

    price = models.FloatField()

    stock_quantity = models.IntegerField()

    def __str__(self):

        return self.product_name
