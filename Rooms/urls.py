from django.urls import path
from . import views

app_name = 'Rooms'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('rooms/', views.rooms, name='rooms'),
    path('contact/', views.contact, name='contact'),
]