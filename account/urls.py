from django.urls import path
from .views import RegisterView , LoginView , logout1

app_name = 'account'

urlpatterns = [
    path('register' , RegisterView.as_view() , name='register'),
    path('' , LoginView.as_view() , name='login'),
    path('logout' ,logout1 , name='logout'),
]