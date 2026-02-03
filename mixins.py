from django.shortcuts import redirect



class LoginRequirdMixins:
    def dispatch(self , request , *args , **kwargs):
        if request.user.is_authenticated == True:
            return redirect('panel:main')
        return super(LoginRequirdMixins ,  self ).dispatch(request , *args , **kwargs)
    
class LogoutRequirdMixins:
    def dispatch(self , request , *args , **kwargs):
        if request.user.is_authenticated == False:
            return redirect('account:login')
        return super(LogoutRequirdMixins ,  self ).dispatch(request , *args , **kwargs)
    
class UperuserRequirdMixins:
    def dispatch(self , request , *args , **kwargs):
        if request.user.is_superuser == False:
            return redirect('account:login')
        return super(UperuserRequirdMixins ,  self ).dispatch(request , *args , **kwargs)
