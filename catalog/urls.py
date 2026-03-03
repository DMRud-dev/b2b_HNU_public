from django.urls import path
from .views import catalog_view, product_detail

urlpatterns = [
    path('', catalog_view, name='catalog'),
    path('product/<int:pk>/', product_detail, name='product_detail'),
]