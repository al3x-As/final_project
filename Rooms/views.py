from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'Rooms/home.html')

def about(request):
    return render(request, 'Rooms/about.html')

def rooms(request):
    return render(request, 'Rooms/rooms.html')

def contact(request):
    return render(request, 'Rooms/contact.html')