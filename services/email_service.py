import smtplib
from email.message import EmailMessage

from config import (
    SENDER_EMAIL,
    SENDER_PASSWORD,
    OWNER_EMAIL
)


def send_low_stock_email(products):
    message = EmailMessage()

    message["Subject"] = "Low Stock Alert: Inventory Products"
    message["From"] = SENDER_EMAIL
    message["To"] = OWNER_EMAIL

    # Create email content
    email_body = """
    Hello,

    Low stock alert!

    The following products have low stock:

    """

    for product in products:
        email_body += f"""
        Product Name: {product["product_name"]}
        Available Quantity: {product["stock_quantity"]}
        Category: {product["category"]}

        """

    email_body += """
    Please arrange for restocking.

    Thank you.
    Inventory Management System
    """

    message.set_content(email_body)

    try:

        with smtplib.SMTP("smtp.gmail.com", 587) as server:

            server.starttls()

            server.login(SENDER_EMAIL, SENDER_PASSWORD)

            server.send_message(message)

        print("Low stock email sent successfully!")

    except Exception as e:

        print("Email sending failed:", e)
