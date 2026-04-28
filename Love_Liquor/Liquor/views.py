from django.shortcuts import render,redirect
#from django.http import HttpResponse
from .forms import RegisterUser,UserCreationForm
from django.contrib  import messages



def home(request):
    return render(request,'home.html')



def register(request):
    if request.method=='POST':
        form=RegisterUser(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Account created successfull !")
            return redirect('login')
    else:
        form=RegisterUser()
        
    return render(request,'register.html',{'form':form})
    #return HttpResponse('<h1>Welcome To Liquor Shop</h1>')

def login(request):
    
    return render(request,'login.html') 