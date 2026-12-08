from django.shortcuts import render, redirect
from django import forms
from django.urls import reverse
from .models import EscapeRoom
from .models import Review
from .filters import RoomFilter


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
    room = EscapeRoom.objects.get(pk=room_id)
    error_message = None

    if request.method == "POST":
        form = EscapeRoomBookingForm(request.POST)
        if form.is_valid():
            players = form.cleaned_data["players"]

            if players < room.min_players or players > room.max_players:
                error_message = f"This room requires between {room.min_players} and {room.max_players} players."
            else:
                if "cart" not in request.session:
                    request.session["cart"] = []

                date_str = str(form.cleaned_data["date"])
                time_slot = form.cleaned_data["time_slot"]
                total_price = room.price_per_player * players

                cart = request.session["cart"]
                cart.append({
                    "room_id": room.id,
                    "title": room.title,
                    "date": date_str,
                    "time_slot": time_slot,
                    "players": players,
                    "total_price": total_price
                })
                request.session["cart"] = cart
                return redirect(reverse("rooms:view_cart"))
    else:
        form = EscapeRoomBookingForm(initial={"players": room.min_players})

    return render(request, "rooms/room_detail.html", {
        "room": room,
        "form": form,
        "error_message": error_message
    })

def quick_add_to_cart(request, room_id):
    room = EscapeRoom.objects.get(pk=room_id)
    if "cart" not in request.session:
        request.session["cart"] = []

    cart = request.session["cart"]
    cart.append({
        "room_id": room.id,
        "title": room.title,
        "date": "To be scheduled",
        "time_slot": "Next Available",
        "players": room.min_players,
        "total_price": room.price_per_player * room.min_players
    })
    request.session["cart"] = cart
    return redirect(reverse("rooms:view_cart"))

def view_cart(request):
    cart = request.session.get("cart", [])
    grand_total = sum(item["total_price"] for item in cart)
    return render(request, "rooms/cart.html", {
        "cart": cart,
        "grand_total": grand_total
    })

def remove_from_cart(request, item_index):
    cart = request.session.get("cart", [])
    if 0 <= item_index < len(cart):
        cart.pop(item_index)
        request.session["cart"] = cart
    return redirect(reverse("rooms:view_cart"))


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

def payment(request):
    return render(request, "rooms/payment.html", {"payment": payment})