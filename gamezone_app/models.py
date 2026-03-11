from django.db import models
import datetime
# Create your models here.

class UserData(models.Model):
    username = models.CharField(max_length=30,unique=True)
    password = models.CharField(max_length=30)
    email = models.EmailField(default="example@gmail.com")
    mobile = models.BigIntegerField()
    address = models.TextField()

    def __str__(self):
        return self.username
    
class gamesData(models.Model):
    name = models.CharField(max_length=50)
    description =models.CharField(max_length=150)
    price =models.CharField(max_length=100)
    times =models.CharField(max_length=70)
    image=models.ImageField(upload_to="static")
    def __str__(self):
        return self.name

class BookingData(models.Model):
    username = models.CharField(max_length=100,null=False,default="username")
    fullname = models.CharField(max_length=100, null=False)
    gender = models.CharField(max_length=10)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    game_type = models.CharField(max_length=100)
    tickets = models.PositiveSmallIntegerField(default=0)
    time_slot = models.CharField(max_length=50)
    booking_date = models.DateField(default=datetime.date.today)
    ticket_url = models.URLField(default="example")
    def __str__(self):
        return self.fullname

from django.db import models


class Cancellation(models.Model):
    username = models.CharField(max_length=50,default="Unavailable")
    fullname = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    game_type = models.CharField(max_length=100)
    booked_date = models.DateField()
    time_slot = models.CharField(max_length=255)
    reason = models.TextField()
    cancel_date = models.DateField(default=datetime.date.today)

    def __str__(self):
        return self.fullname
