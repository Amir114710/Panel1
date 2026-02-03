from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    title = models.CharField(max_length=250 , verbose_name='نام دسته بندی')
    created = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ('-created',)
        verbose_name = "دسته بندی"
        verbose_name_plural = 'دسته بندی ها'

class Product(models.Model):
    title = models.CharField(max_length=500 , verbose_name='نام کالا')
    category = models.ManyToManyField(Category , related_name='categories' , verbose_name='دسته بندی')
    count = models.IntegerField(default=0 , verbose_name='تعداد')
    count_staff = models.IntegerField(default=0 , verbose_name='تعداد برای کارمند')
    count_superuser = models.IntegerField(default=0 , verbose_name='تعدادبرای کاربر اصلی')
    price = models.IntegerField(default=0 , verbose_name='قیمت')
    created = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ('-created',)
        verbose_name = "کالا"
        verbose_name_plural = "کالا ها"

class Buy(models.Model):
    product_name = models.CharField(max_length=550 , verbose_name='نام کالا' , null=True , blank=True)
    count_product = models.IntegerField(default=0 , verbose_name='تعداد کالا' , null=True , blank=True)
    user = models.ForeignKey(User , related_name='users' , on_delete=models.CASCADE , verbose_name='نام کاربر فروشنده' , null=True , blank=True)
    full_name = models.CharField(max_length=650 , verbose_name='نام خریدار' , null=True , blank=True)
    price = models.IntegerField(default=0 , verbose_name='مبلغ کل' , null=True , blank=True)
    created = models.DateField(auto_now_add=True)

    def __str__(self):
        return super().__str__()

    class Meta:
        ordering = ('-created',)
        verbose_name = 'تستی خرید'
        verbose_name_plural = "خرید تستی ها"

class Basket(models.Model):
    product_title = models.CharField(max_length=550 , verbose_name='نام کالا')
    price = models.IntegerField(default=0 , verbose_name='قیمت')
    count = models.IntegerField(default=0 , verbose_name='تعداد')
    status = models.BooleanField(default=True , verbose_name='وضعیت')
    created = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.product_title
    
    class Meta:
        ordering = ('-created',)
        verbose_name = 'سبد خرید'
        verbose_name_plural = 'سبد های خرید'

class Checkout(models.Model):
    user = models.ForeignKey(User , on_delete=models.CASCADE , related_name='users_check' , verbose_name='فروشنده' , null=True)
    products = models.ManyToManyField(Basket , related_name='baskets' , verbose_name='کالا ها', null=True)
    full_name = models.CharField(max_length=550 , verbose_name='نام')
    price = models.IntegerField(default=0 , verbose_name='مبلغ خرید')
    count = models.IntegerField(default=0 , verbose_name='تعداد')
    created = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.full_name
    
    class Meta:
        ordering = ('-created',)
        verbose_name = 'خرید'
        verbose_name_plural = ' خریدها'