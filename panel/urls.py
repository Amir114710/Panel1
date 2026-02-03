from django.urls import path
from .views import BuyDelete, CheckOutDelete, CheckoutDetailView, HomeView , BuyView , BuyListView

app_name = 'panel'

urlpatterns=[
    path('' , HomeView.as_view() , name='main'),
    path('buy/<int:pk>' , BuyView.as_view() , name='buy'),
    path('buy/delete/<int:pk>' , BuyDelete.as_view() , name='buy_delet'),
    path('buy/list' , BuyListView.as_view() , name='buy_list'),
    path('checkout/detail/<int:pk>' , CheckoutDetailView.as_view() , name='checkout_detail'),
    path('checkout/delete/<int:pk>' , CheckOutDelete.as_view() , name='checkout_delete'),
]