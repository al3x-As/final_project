from django import forms
from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404
from django.urls import reverse
from django.contrib.admin.views.decorators import staff_member_required
from rooms.models import EscapeRoom, Review

#create a form class for all the info of rooms
class EscapeRoomForm(forms.Form):
    THEME_CHOICES = [
        ("Horror", "Horror"),
        ("Sci-Fi", "Sci-Fi"),
        ("Mystery", "Mystery"),
        ("Adventure", "Adventure"),
        ("Historical", "Historical"),
    ]

    DIFFICULTY_CHOICES = [
        ("Easy", "Easy"),
        ("Medium", "Medium"),
        ("Hard", "Hard"),
    ]

    title = forms.CharField(label="Room Title", max_length=100)
    theme = forms.ChoiceField(label="Theme", choices=THEME_CHOICES)
    story = forms.CharField(label="Story", widget=forms.Textarea)
    difficulty = forms.ChoiceField(label="Difficulty", choices=DIFFICULTY_CHOICES)
    duration_minutes = forms.IntegerField(label="Duration (Minutes)", min_value=15, max_value=180, initial=60)
    min_players = forms.IntegerField(label="Min Players", min_value=1, max_value=10, initial=2)
    max_players = forms.IntegerField(label="Max Players", min_value=1, max_value=12, initial=6)
    price_per_player = forms.DecimalField(label="Price per Player", min_value=1, max_digits=6, decimal_places=2)
    image_url = forms.CharField(label="Image URL", required=False)
    is_available = forms.BooleanField(label="Available", required=False, initial=True)


@staff_member_required
def admin_panel(request):
    rooms = EscapeRoom.objects.all() #display all the rooms
    reviews = Review.objects.all().order_by("-created_at") #display all the reviews and sort them by the newest

    return render(request, "staff_panel/admin_panel.html", {
        "rooms": rooms,
        "reviews": reviews,
        "total_rooms": rooms.count(),
        "total_reviews": reviews.count(),
    })


@staff_member_required
def admin_add_room(request):
    if request.method == "POST":
        form = EscapeRoomForm(request.POST)
       
        if form.is_valid():
            #store all the info for a new room
            new_room = EscapeRoom(
                title=form.cleaned_data["title"],
                theme=form.cleaned_data["theme"],
                story=form.cleaned_data["story"],
                difficulty=form.cleaned_data["difficulty"],
                duration_minutes=form.cleaned_data["duration_minutes"],
                min_players=form.cleaned_data["min_players"],
                max_players=form.cleaned_data["max_players"],
                price_per_player=form.cleaned_data["price_per_player"],
                image_url=form.cleaned_data["image_url"],
                is_available=form.cleaned_data["is_available"],
            )
            new_room.save()
            return HttpResponseRedirect(reverse("staff_panel:admin_panel"))
        else:
            return render(request, "staff_panel/admin_room_form.html", {
                "form": form,
                "action": "Add New Escape Room",
            })

    return render(request, "staff_panel/admin_room_form.html", {
        "form": EscapeRoomForm(),
        "action": "Add New Escape Room",
    })


@staff_member_required
def admin_delete_room(request, room_id):
    if request.method == "POST":
        room = EscapeRoom.objects.get(id=room_id)
        room.delete()
    return HttpResponseRedirect(reverse("staff_panel:admin_panel"))


@staff_member_required
def admin_delete_review(request, review_id):
    if request.method == "POST":
        review = Review.objects.get(id=review_id)
        review.delete()
    return HttpResponseRedirect(reverse("staff_panel:admin_panel"))