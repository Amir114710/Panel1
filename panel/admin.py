from django.contrib import admin
from .models import Product , Category , Buy , Basket , Checkout

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Basket)
admin.site.register(Checkout)