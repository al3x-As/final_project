from django.shortcuts import render, redirect, get_object_or_404
from django import forms
from django.urls import reverse
from .models import EscapeRoom
from .models import Review
from .filters import RoomFilter
from django.http import HttpResponseRedirect 
from django.utils import timezone

reviews_list = []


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
        widget=forms.DateInput(attrs={"type": "date", "class": "form-control","min": timezone.localdate().isoformat()}) #also clarify the current date as the minimum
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
    



class ReviewForm(forms.ModelForm):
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
    available_rooms = EscapeRoom.objects.filter(is_available=True) #filter the room by availability

    rooms_filter = RoomFilter(request.GET, queryset=available_rooms)#takes the class, identify which rooms can be filtered
  
    return render(request, "rooms/rooms.html", {'filter': rooms_filter})


def room_detail(request, room_id):
    room = get_object_or_404(EscapeRoom, id=room_id, is_available=True) #gets the detail info of a specific available room or 404 message if not exist
    
    form = EscapeRoomBookingForm(initial={"players": room.min_players}) #display the booking form and set default value for the players
    return render(request, "rooms/room_detail.html", {
                "room": room,
                "form": form
            })

def add_to_cart(request, room_id):
    room = get_object_or_404(EscapeRoom, id=room_id, is_available=True) #gets the detail info of a specific available room or 404 message if not exist

    if request.method == 'POST':
        form = EscapeRoomBookingForm(request.POST)
        if form.is_valid():
            if "cart" not in request.session:
                request.session["cart"] = []

            #store the data that the user enter and save them into a session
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
        return HttpResponseRedirect(reverse("rooms:room_detail", args=[room_id]))
       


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

    
    del request.session["cart"][item_index]
    request.session.modified = True

    return HttpResponseRedirect(reverse("rooms:view_cart"))


def clear_cart(request):
    request.session["cart"] = []
    return redirect(reverse("rooms:view_cart"))


def reviews(request):
    return render(request, "rooms/reviews.html", {
        "form": ReviewForm(),
        "reviews": reviews_list,
    })


def add_review(request):
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():

            #store all the info that the user enter in the review form and display them into the review list
            room = form.cleaned_data["room"]
            rating = form.cleaned_data["rating"]
            comment = form.cleaned_data["comment"]
            reviews_list.append({
                "user": request.user,
                "room": room,
                "rating": rating,
                "comment": comment,
            })
            return HttpResponseRedirect(reverse("rooms:reviews"))
        else:
            return render(request, "rooms/reviews.html", {
                "form": form,
                "reviews": reviews_list,
            })
    else:
        return render(request, "rooms/reviews.html", {
            "form": ReviewForm(),
            "reviews": reviews_list,
        })

def checkout(request):    
    return render(request, "rooms/checkout.html")