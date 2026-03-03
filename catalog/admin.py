from django.contrib import admin
from mptt.admin import DraggableMPTTAdmin
from .models import Product, Category, ProductImage, CurrencyRate

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 5
    max_num = 5

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    inlines = [ProductImageInline]
    list_display = ['name', 'code', 'manufacturer', 'is_in_availability']

admin.site.register(Category, DraggableMPTTAdmin)
admin.site.register(CurrencyRate)
