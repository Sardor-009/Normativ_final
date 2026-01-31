from django.db import models


class Product(models.Model):
    title = models.CharField(max_length=300)
    price=models.DecimalField(decimal_places=2, max_digits=10)
    quantity = models.IntegerField()

    def __str__(self):
        return self.title

class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    def __str__(self):
        return self.product.title