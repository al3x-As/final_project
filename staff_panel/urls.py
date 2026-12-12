from django.urls import path
from . import views

app_name = "staff_panel"

urlpatterns = [
    
    # In-Site Admin Panel Routes
    path("staff-admin/", views.admin_panel, name="admin_panel"),
    path("staff-admin/rooms/add/", views.admin_add_room, name="admin_add_room"),
    path("staff-admin/rooms/<int:room_id>/delete/", views.admin_delete_room, name="admin_delete_room"),
    path("staff-admin/reviews/<int:review_id>/delete/", views.admin_delete_review, name="admin_delete_review"),
]