from django import forms
from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from django.urls import reverse
from django.http import HttpResponseRedirect
from rooms.models import EscapeRoom, Review


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email"]
        widgets = {
            "username": forms.TextInput(attrs={"class": "profile-input"}),
            "first_name": forms.TextInput(attrs={"class": "profile-input"}),
            "last_name": forms.TextInput(attrs={"class": "profile-input"}),
            "email": forms.EmailInput(attrs={"class": "profile-input"}),
        }


@login_required
def dashboard(request):
    user_reviews = Review.objects.filter(user=request.user).order_by("-created_at")
    cart_items = request.session.get("cart", [])
    recent_ids = request.session.get("recently_viewed", [])
    recently_viewed_rooms = EscapeRoom.objects.filter(id__in=recent_ids)

    return render(request, "dashboard/dashboard.html", {
        "user_reviews": user_reviews,
        "cart_items": cart_items,
        "recently_viewed_rooms": recently_viewed_rooms,
    })


@login_required
def edit_profile(request):
    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return HttpResponseRedirect(reverse("dashboard:dashboard"))
        else:
            return render(request, "dashboard/edit_profile.html", {
                "form": form
            })
    else:
        form = ProfileUpdateForm(instance=request.user)
        return render(request, "dashboard/edit_profile.html", {
            "form": form
        })