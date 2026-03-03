from mptt.templatetags.mptt_tags import cache_tree_children
from decimal import Decimal 
from .models import Product, Category, CurrencyRate
from baners.models import Banner
from django.contrib.auth.decorators import login_required
from django.shortcuts import render 
from .models import Product, Category 
from django.db.models import Q  
from mptt.templatetags.mptt_tags import cache_tree_children
from django.shortcuts import get_object_or_404

@login_required
def catalog_view(request):
    query = request.GET.get('q')
    category_id = request.GET.get('category')

    products = Product.objects.all()

    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(code__icontains=query)
        )

    active_category = None
    active_category_ids = set()

    if category_id:
        active_category = Category.objects.get(id=category_id)
        descendants = active_category.get_descendants(include_self=True)
        products = products.filter(category__in=descendants)

        active_category_ids = set(
            active_category.get_ancestors(include_self=True)
            .values_list('id', flat=True)
        )

    rate_obj = CurrencyRate.objects.first()
    rate = rate_obj.usd_to_uah if rate_obj else Decimal("1")

    product_list = []

    for product in products:
        price_usd = getattr(product, request.user.price_category)
        price_uah = round(price_usd * rate, 2)
        first_image = product.images.first()
        is_in_availability = product.is_in_availability

        product_list.append({
            'obj': product,
            'price_usd': price_usd,
            'price_uah': price_uah,
            'image': first_image,
            'is_in_availability': is_in_availability
        })


    categories = cache_tree_children(Category.objects.all())

    banners = Banner.objects.filter(is_active=True)



    return render(request, 'catalog.html', {
        'products': product_list,
        'categories': categories,
        'active_category': active_category,
        'active_category_ids': active_category_ids,
        'banners': banners,
    })

@login_required 
def product_detail(request, pk): 
    product = get_object_or_404(Product, pk=pk) 

    rate_obj = CurrencyRate.objects.first() 
    rate = rate_obj.usd_to_uah if rate_obj else Decimal("1") 
    price_usd = getattr(product, request.user.price_category) 
    price_uah = round(price_usd * rate, 2) 
    images = product.images.all() 

    return render(request, 'product_detail.html', 
                  { 'product': product, 'price_usd': price_usd, 
                   'price_uah': price_uah, 'images': images, })