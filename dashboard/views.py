from django import forms
from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from django.urls import reverse
from django.http import HttpResponseRedirect
from rooms.models import EscapeRoom, Review


class EditProfileForm(forms.Form):
    first_name = forms.CharField(
        label="First Name",
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={"class": "profile-input"})
    )
    last_name = forms.CharField(
        label="Last Name",
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={"class": "profile-input"})
    )
    email = forms.EmailField(
        label="Email Address",
        required=False,
        widget=forms.EmailInput(attrs={"class": "profile-input"})
    )

@login_required
def dashboard(request):
    user_reviews = Review.objects.filter(user=request.user).order_by("-created_at")
    cart_items = request.session.get("cart", [])
    

    return render(request, "dashboard/dashboard.html", {
        "user_reviews": user_reviews,
        "cart_items": cart_items,
    })


@login_required
def edit_profile(request):
    user = request.user

    if request.method == "POST":
        form = EditProfileForm(request.POST)
        if form.is_valid():
            first_name = form.cleaned_data["first_name"]
            last_name = form.cleaned_data["last_name"]
            email = form.cleaned_data["email"]

            user.first_name = first_name
            user.last_name = last_name
            user.email = email
            user.save()

            return HttpResponseRedirect(reverse("dashboard:dashboard"))
        else:
            return render(request, "dashboard/edit_profile.html", {
                "form": form
            })
    else:
        form = EditProfileForm(initial={
            "first_name": user.first_name,
            "last_name": user.last_name,
            "email": user.email,
        })
        return render(request, "dashboard/edit_profile.html", {
            "form": form
        })