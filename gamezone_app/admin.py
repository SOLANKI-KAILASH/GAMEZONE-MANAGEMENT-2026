from django.contrib import admin
from .models import UserData,gamesData,BookingData,Cancellation

# Register your models here.
# username - pravin , password - 1234

class showUserData(admin.ModelAdmin):
    list_display=["username","password","email","mobile","address"]
admin.site.register(UserData,showUserData)

class showgamesData(admin.ModelAdmin):
    list_display=["name","description","price","times","image"]
admin.site.register(gamesData,showgamesData)

class ShowBookingData(admin.ModelAdmin):
    list_display = ('username','fullname', 'gender', 'email', 'phone', 'game_type', 'tickets','time_slot','booking_date','ticket_url')

admin.site.register(BookingData, ShowBookingData)


class showCancellation(admin.ModelAdmin):
    list_display=["username","fullname","email","phone","game_type","booked_date","time_slot","reason","cancel_date"]
admin.site.register(Cancellation,showCancellation)

