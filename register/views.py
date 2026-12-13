from django.shortcuts import render 
from . forms import RegisterForm
from django.urls import reverse
from django.contrib.auth import login, authenticate
from django.http import HttpResponseRedirect 

# Create your views here.  
def register(request):

    if request.method == "POST":
        form = RegisterForm(request.POST)  
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse("login"))

    else:
        form = RegisterForm()

    return render(request, "register/register.html", {"form": form})


