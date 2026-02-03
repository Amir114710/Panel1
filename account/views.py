from django.http import HttpResponse
from django.shortcuts import render , redirect
from django.contrib.auth import login , authenticate , logout
from django.contrib.auth.models import User
from django.views import View
from django.urls import reverse
from mixins import *

class RegisterView(UperuserRequirdMixins , View):
    template_name = 'account/register_form.html'

    def get(self , request):
        if request.user.is_authenticated == False :
            return render(request , self.template_name , {})
        return redirect(reverse('panel:main'))
    def post(self , request):
        if request.user.is_authenticated == False :
            username = request.POST.get('username')
            password = request.POST.get('password')
            email = 'amir@gmail.com'
            user = User.objects.create_user(username=username , password=password , email=email , is_superuser=False , is_staff = True)
            login(request , user)
        return redirect(reverse('panel:main'))
    
class LoginView(LoginRequirdMixins , View):
    template_name = 'account/login_form.html'
    def get(self , request):
        if request.user.is_authenticated == False :
            return render(request , self.template_name , {})
        return redirect(reverse('panel:main'))
    def post(self , request):
        if request.user.is_authenticated == False :
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                print(user.username)
                login(request , user)
                return redirect(reverse('panel:main'))
            return render(request , self.template_name , {})
        
def logout1(request):
    if request.user.is_authenticated == False:
        return redirect(reverse('panel:main'))
    if request.user.is_authenticated == True:
        logout(request)
        return redirect(reverse('account:login'))
    if logout == True:
        return redirect(reverse('account:login'))
    return render(request , 'logout/logout.html')
