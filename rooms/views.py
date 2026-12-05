from django.shortcuts import render, redirect
from django import forms
from django.urls import reverse
from .models import EscapeRoom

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


# Create your views here.


def rooms(request):
    available_rooms = EscapeRoom.objects.filter(is_available=True)
    return render(request, "rooms/rooms.html", {
        "rooms": available_rooms
    })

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
    return render(request, "rooms/reviews.html")