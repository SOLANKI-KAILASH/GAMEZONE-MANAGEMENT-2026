from django.shortcuts import render, HttpResponse, get_object_or_404
from django.db import IntegrityError
from django.core.mail import EmailMessage
from .models import UserData, gamesData, BookingData, Cancellation

from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import landscape, letter
from io import BytesIO
import qrcode
import cloudinary.uploader


# Static Pages
def index(request):
    return render(request, "index.html")

def games(request):
    gamesDetails = gamesData.objects.all()

    return render(request, "games.html", {"gamesDetails": gamesDetails})

def services(request):
    return render(request, "services.html")

def gallery(request):
    return render(request, "gallery.html")

def about(request):
    return render(request, "about.html")


# User Registration
def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        address = request.POST.get("address")
        try:
            user = UserData(
                username=username,
                password=password,
                email=email,
                mobile=mobile,
                address=address
            )
            user.save()
            return render(request, "register.html", {"message": "You have Successfully Registered !!"})
        except IntegrityError:
            return render(request, "register.html", {"message": "Username already exists!"})
    return render(request, "register.html")


# User Login
def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        try:
            user = UserData.objects.get(username=username)
            if user.password == password:
                request.session['username'] = user.username
                return render(request, "index.html", {"user": user})
            else:
                return render(request, "login.html", {"message": "Incorrect password!"})
        except UserData.DoesNotExist:
            return render(request, "login.html", {"message": "Username does not exist!"})
    return render(request, "login.html")


# Logout
def logout(request):
    request.session.flush()
    return render(request, "index.html")


# Booking View
def booking(request):
    gamesDetails = gamesData.objects.all()

    if 'username' not in request.session:
        return render(request, "login_games.html")

    

    logged_in_user = request.session['username']
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        gender = request.POST.get("gender")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        game_type = request.POST.get("games")
        tickets = request.POST.get("tickets")
        time_slot = request.POST.get("time_slot")
        booking_date = request.POST.get("booking_date")

        # Create PDF Ticket
        page_size = landscape(letter)
        buffer = BytesIO()
        p = canvas.Canvas(buffer, pagesize=page_size)
        width, height = page_size

        p.setFont("Helvetica-Bold", 50)
        p.drawString(200, height - 60, "Ved Play Zone Ticket")

        p.setFont("Helvetica", 24)
        p.drawString(50, height - 170, f"Name: {fullname}")
        p.drawString(50, height - 220, f"Email: {email}")
        p.drawString(50, height - 270, f"Phone: {phone}")
        p.drawString(50, height - 320, f"Game Type: {game_type}")
        p.drawString(50, height - 370, f"Number of Tickets: {tickets}")
        p.drawString(50, height - 420, f"Time Slot: {time_slot}")
        p.drawString(50, height - 470, f"Booking Date: {booking_date}")

        p.showPage()
        p.save()
        buffer.seek(0)

        # Upload to Cloudinary
        cloudinary_response = cloudinary.uploader.upload(
            buffer,
            resource_type="auto",
            format="pdf",
            type="upload",
            access_mode="public",
            public_id=f"Play_Zone_Ticket_{fullname.replace(' ', '_')}"
        )
        ticket_url = cloudinary_response.get("url")

        # Generate QR Code
        qr = qrcode.make(ticket_url)
        qr_bytes = BytesIO()
        qr.save(qr_bytes, format="PNG")
        qr_bytes.seek(0)

        # Save Booking
        BookingData.objects.create(
            username=logged_in_user,
            fullname=fullname,
            gender=gender,
            email=email,
            phone=phone,
            address=address,
            game_type=game_type,
            tickets=tickets,
            time_slot=time_slot,
            booking_date=booking_date,
            ticket_url=ticket_url
        )

        # Send Email
        subject = "Your GameZone Ticket With QR Code"
        message = f"Dear {fullname},\n\nYour Game Zone Ticket has been generated successfully. Scan the QR code to access your Ticket.\n\nBest Regards,\nVed Play Zone"
        email_msg = EmailMessage(subject, message, "your-email@gmail.com", [email])
        email_msg.attach("gamezone_ticket.png", qr_bytes.getvalue(), "image/png")
        email_msg.send()

        return HttpResponse("<script>alert('Your ticket has been booked successfully! Check your mails for QR code.');window.location.href='/';</script>")

    return render(request, "booking.html", {"gamesDetails": gamesDetails})


# Cancellation View
def cancel(request):
    gamesDetails = gamesData.objects.all()

    if 'username' not in request.session:
        return render(request, "login_cancel.html")

    logged_in = request.session['username']
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        game_type = request.POST.get("games")
        booked_date = request.POST.get("booked_date")
        time_slot = request.POST.get("time_slot")
        reason = request.POST.get("reason")

        Cancellation.objects.create(
            username=logged_in,
            fullname=fullname,
            email=email,
            phone=phone,
            game_type=game_type,
            booked_date=booked_date,
            time_slot=time_slot,
            reason=reason
        )

        subject = "Playzone Ticket Cancellation Notification"
        message = f"Dear {fullname},\n\nYour Game Zone Ticket has been cancelled successfully.\nWe hope to see you back soon for more fun and exciting games!\n\nRegards,\nVed Play Zone"
        email_msg = EmailMessage(subject, message, "your-email@gmail.com", [email])
        email_msg.send()

        return HttpResponse("<script>alert('Your ticket has been cancelled successfully! Check your mails.');window.location.href='/';</script>")

    return render(request, "cancel.html", {"gamesDetails": gamesDetails})


# Login for Booking
def login_games(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        try:
            user = UserData.objects.get(username=username)
            if user.password == password:
                request.session['username'] = user.username
                return render(request, "booking.html", {"user": user})
            else:
                return render(request, "login_games.html", {"message": "Incorrect password!"})
        except UserData.DoesNotExist:
            return render(request, "login_games.html", {"message": "Username does not exist!"})
    return render(request, "login_games.html")


# Login for Cancellation
def login_cancel(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        try:
            user = UserData.objects.get(username=username)
            if user.password == password:
                request.session['username'] = user.username
                return render(request, "cancel.html", {"user": user})
            else:
                return render(request, "login_cancel.html", {"message": "Incorrect password!"})
        except UserData.DoesNotExist:
            return render(request, "login_cancel.html", {"message": "Username does not exist!"})
   