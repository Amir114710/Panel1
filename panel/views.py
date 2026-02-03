from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.generic import TemplateView , View
from .models import Product , Basket , Checkout
from django.db.models import Sum
from mixins import *

class HomeView(LogoutRequirdMixins, TemplateView):
    template_name = 'panel/index.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product_check = Product.objects.all()
        for x in product_check:
            if x.count >= 1:    
                context['products'] = Product.objects.all()
        context['all_price'] = Checkout.objects.all().aggregate(Sum('price'))['price__sum']
        context['checkouts'] = Checkout.objects.all()
        return context
    
class BuyView(LogoutRequirdMixins , View):
    def get(self , request , pk):
        product = get_object_or_404(Product , id=pk)
        count = request.GET.get('count')
        product.count -= int(count)
        if request.user.is_superuser == True:
            product.count_superuser -= int(count)
        if request.user.is_staff == False:
            product.count_staff -= int(count)
        product.save()
        product_title = product.title
        price = product.price * int(count)
        Basket.objects.create(product_title = product_title , price=price , count=count)
        return redirect(reverse('panel:main'))

class BuyDelete(LogoutRequirdMixins , View):
    def get(self , request , pk):
        product = get_object_or_404(Basket , id=pk)
        product.delete()
        return redirect(reverse('panel:buy_list'))
    
class BuyListView(LogoutRequirdMixins , View):
    template_name = 'panel/basket.html'
    def get(self , request):
        products = Basket.objects.filter(status=True)
        total_price = Basket.objects.filter(status=True).aggregate(Sum('price'))['price__sum']
        total_count = Basket.objects.filter(status=True).aggregate(Sum('count'))['count__sum']
        return render(request , self.template_name , {'products':products , 'price':total_price , 'count':total_count})
    def post(self , request):
        product = Basket.objects.filter(status=True)
        full_name = request.POST.get('full_name')
        price = request.POST.get('price')
        count = request.POST.get('count')
        chekout = Checkout.objects.create(full_name=full_name , price=price , user=request.user ,count=count )
        for x in product:
            chekout.products.add(x)
            chekout.save()
        Basket.objects.all().update(status=False)
        return redirect(reverse('panel:main'))

class CheckoutDetailView(View):
    template_name = 'panel/checkout-detail.html'
    def get(self , request , pk):
        checkout = get_object_or_404(Checkout , id=pk)
        return render(request , self.template_name , {'book':checkout})
    
class CheckOutDelete(LogoutRequirdMixins , View):
    def get(self , request , pk):
        product = get_object_or_404(Checkout , id=pk)
        product.delete()
        return redirect(reverse('panel:main'))