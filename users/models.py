from django.contrib.auth.models import AbstractUser
from django.db import models

class PriceCategory(models.TextChoices):
    PRICE_1 = 'price1', 'Price 1'
    PRICE_2 = 'price2', 'Price 2'
    PRICE_3 = 'price3', 'Price 3'
    PRICE_4 = 'price4', 'Price 4'
    PRICE_5 = 'price5', 'Price 5'


class User(AbstractUser):
    phone = models.CharField(max_length=20)
    delivery_address = models.TextField()
    price_category = models.CharField(
        max_length=20,
        choices=PriceCategory.choices,
        default=PriceCategory.PRICE_1
    )
