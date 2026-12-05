from django.contrib import admin
from django.urls import include, path
from . import views

app_name = "register"

urlpatterns = [
	path('register/', views.register, name="register"),
    path('profile/', views.profile, name="profile"),

]
