from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape
from reportlab.lib.units import inch
from datetime import datetime

def generate_ticket_pdf(user_name, game_name, booking_date, booking_time, number_of_tickets, total_price, booking_id, status):
    # Define ticket size: 3.5 x 2.5 inches (increased height for better content fit)
    width, height = 3.5 * inch, 2.5 * inch
    c = canvas.Canvas(f"ticket_{booking_id}.pdf", pagesize=(width, height))

    # Set fonts for the ticket
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(width / 2, height - 0.3 * inch, "Game Zone Ticket")

    c.setFont("Helvetica", 10)
    # Positioning text dynamically with a little gap between each piece of information
    y_position = height - 0.6 * inch
    c.drawString(0.3 * inch, y_position, f"Name: {user_name}")
    y_position -= 0.2 * inch
    c.drawString(0.3 * inch, y_position, f"Game: {game_name}")
    y_position -= 0.2 * inch
    c.drawString(0.3 * inch, y_position, f"Date: {booking_date}")
    y_position -= 0.2 * inch
    c.drawString(0.3 * inch, y_position, f"Time: {booking_time}")
    y_position -= 0.2 * inch
    c.drawString(0.3 * inch, y_position, f"Tickets: {number_of_tickets}")
    y_position -= 0.2 * inch
    c.drawString(0.3 * inch, y_position, f"Total: Rs. {total_price}")
    y_position -= 0.2 * inch
    c.drawString(0.3 * inch, y_position, f"Booking ID: {booking_id}")
    y_position -= 0.2 * inch
    c.drawString(0.3 * inch, y_position, f"Status: {status}")

    # Save the PDF
    c.save()

# Example usage
generate_ticket_pdf(
    user_name="John Doe",
    game_name="Laser Tag",
    booking_date="2025-04-17",
    booking_time="15:00",
    number_of_tickets=2,
    total_price="500.00",
    booking_id="GZ123456",
    status="Booked"
)
