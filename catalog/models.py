from django.db import models
from django.conf import settings
from mptt.models import MPTTModel, TreeForeignKey

class CurrencyRate(models.Model):
    usd_to_uah = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"USD rate: {self.usd_to_uah}"


class Category(MPTTModel):
    name = models.CharField(max_length=255)

    parent = TreeForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='child_categories'
    )

    class MPTTMeta:
        order_insertion_by = ['name']

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=100)
    manufacturer = models.CharField(max_length=255)

    price1 = models.DecimalField(max_digits=10, decimal_places=2)
    price2 = models.DecimalField(max_digits=10, decimal_places=2)
    price3 = models.DecimalField(max_digits=10, decimal_places=2)
    price4 = models.DecimalField(max_digits=10, decimal_places=2)
    price5 = models.DecimalField(max_digits=10, decimal_places=2)

    is_in_availability = models.BooleanField(default=False)
    short_description = models.TextField()
    full_description = models.TextField()

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def get_price_for_user(self, user):
        return getattr(self, user.price_category)

    def get_price_uah(self):
        rate = CurrencyRate.objects.first()
        if rate:
            return rate.usd_to_uah
        return 1

class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(upload_to='media/products/')
