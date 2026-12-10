from django.shortcuts import render, redirect
from django import forms
from django.urls import reverse
from .models import EscapeRoom
from .models import Review
from .filters import RoomFilter
from django.http import HttpResponseRedirect 

class EscapeRoomBookingForm(forms.Form):
    TIME_SLOTS = [
        ("16:00", "16:00"),
        ("17:30", "17:30"),
        ("19:00", "19:00"),
        ("20:30", "20:30"),
        ("22:00", "22:00"),
    ]

    date = forms.DateField(
        label="Select Date",
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control"})
    )
    time_slot = forms.ChoiceField(
        label="Select Time Slot",
        choices=TIME_SLOTS,
        widget=forms.Select(attrs={"class": "form-select"})
    )
    players = forms.IntegerField(
        label="Number of Players",
        min_value=2,
        max_value=8,
        initial=2,
        widget=forms.NumberInput(attrs={"class": "form-control"})
    )

class ReviewForm(forms.Form):
    class Meta:
        model = Review
        fields = ['room', 'rating', 'comment']
        widgets = {
            'room': forms.Select(attrs={'class': 'review-input'}),
            'rating': forms.Select(attrs={'class': 'review-input'}),
            'comment': forms.Textarea(attrs={
                'class': 'review-textarea',
                'rows': 3,
                'placeholder': 'Share your escape room experience...'
            }),
        }

# Create your views here.


def rooms(request):
    available_rooms = EscapeRoom.objects.filter(is_available=True)

    rooms_filter = RoomFilter(request.GET, queryset=available_rooms)
  
    return render(request, "rooms/rooms.html", {'filter': rooms_filter})


def room_detail(request, room_id):
    room = EscapeRoom.objects.get(id=room_id)

    if request.method == 'POST':
        form = EscapeRoomBookingForm(request.POST)
        if form.is_valid():
            if "cart" not in request.session:
                request.session["cart"] = []

            date = form.cleaned_data["date"]
            time_slot = form.cleaned_data["time_slot"]
            players = form.cleaned_data["players"]

            request.session["cart"] += [{
                "title": room.title,
                "date": str(date),
                "time_slot": time_slot,
                "players": players,
                "total_price": room.price_per_player * players,
            }]
            return HttpResponseRedirect(reverse("rooms:view_cart"))

        else:            
            return render(request, "rooms/room_detail.html", {
                "room": room,
                "form": form
            })
    else:
        form = EscapeRoomBookingForm(initial={"players": room.min_players})
        return render(request, "rooms/room_detail.html", {
            "room": room,
            "form": form
        })


def view_cart(request):
    if "cart" not in request.session:
        request.session["cart"] = []

    cart = request.session["cart"]
    grand_total = sum(item.get("total_price", 0) for item in cart)
    return render(request, "rooms/cart.html", {
        "cart": cart,
        "grand_total": grand_total
    })

def remove_from_cart(request, item_index):
    if "cart" not in request.session:
        request.session["cart"] = []

    if 0 <= item_index < len(request.session["cart"]):
        del request.session["cart"][item_index]
        request.session.modified = True

    return HttpResponseRedirect(reverse("rooms:view_cart"))


def clear_cart(request):
    request.session["cart"] = []
    return redirect(reverse("rooms:view_cart"))


def reviews(request):
    if request.method == "POST" and request.user.is_authenticated:
        room_id = request.POST.get("room")
        rating = request.POST.get("rating")
        comment = request.POST.get("comment")

        selected_room = EscapeRoom.objects.get(id=room_id)
        new_review = Review(
            user=request.user,
            room=selected_room,
            rating=rating,
            comment=comment
        )
        new_review.save()
        return redirect("rooms:reviews")

    return render(request, "rooms/reviews.html", {
        "rooms": EscapeRoom.objects.all(),
        "reviews": Review.objects.all().order_by("-created_at")
    })

