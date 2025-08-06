from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    discount_percent = models.PositiveIntegerField(default=0)  # e.g., 10 for 10%

    def get_discounted_price(self):
        return self.price * (1 - self.discount_percent / 100)

    def __str__(self):
        return self.title
