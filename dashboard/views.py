from django import forms
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.http import HttpResponseRedirect
from rooms.models import Review


class EditProfileForm(forms.Form):
    first_name = forms.CharField(
        label="First Name",
        max_length=30,
        required=False,
        widget=forms.TextInput(attrs={"class": "profile-input"})
    )
    last_name = forms.CharField(
        label="Last Name",
        max_length=30,
        required=False,
        widget=forms.TextInput(attrs={"class": "profile-input"})
    )
    email = forms.EmailField(
        label="Email Address",
        max_length=50,
        required=False,
        widget=forms.EmailInput(attrs={"class": "profile-input"})
    )

@login_required
def dashboard(request):
    user_reviews = Review.objects.filter(user=request.user).order_by("-created_at") #finds the reviews from the database that the current looged in user has create
    cart_items = request.session.get("cart", []) #search the cart from session
    

    return render(request, "dashboard/dashboard.html", {
        "user_reviews": user_reviews,
        "cart_items": cart_items,
    })


@login_required
def edit_profile(request):
    user = request.user #identify the current user and store him

    if request.method == "POST":
        form = EditProfileForm(request.POST) #takes the information sumitted by the user in the form and store them
        if form.is_valid():
            #validate and store information entered by the users
            first_name = form.cleaned_data["first_name"]
            last_name = form.cleaned_data["last_name"]
            email = form.cleaned_data["email"]

            #updates the users information
            user.first_name = first_name
            user.last_name = last_name
            user.email = email
            user.save() #saves the changes in the database

            return HttpResponseRedirect(reverse("dashboard:dashboard"))
        else:
            return render(request, "dashboard/edit_profile.html", {
                "form": form
            })
    else:
        form = EditProfileForm(initial={ #display the form with some default informations
            "first_name": user.first_name,
            "last_name": user.last_name,
            "email": user.email,
        })
        return render(request, "dashboard/edit_profile.html", {
            "form": form
        })