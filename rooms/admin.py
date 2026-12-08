from django.contrib import admin

# Register your models here.
from .models import EscapeRoom
from .models import Review

# Register your models here. 
admin.site.register(EscapeRoom) 
admin.site.register(Review) 

