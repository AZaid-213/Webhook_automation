import smtplib
from email.message import EmailMessage

def send_email(name, email, address, analysis):

    sender_email = "3@gmail.com"
    app_password = "your app password here"

    msg = EmailMessage()
    msg["Subject"] = "New Lead Received"
    msg["From"] = sender_email
    msg["To"] = sender_email

    msg.set_content(f"""
New Lead Details:

Name: {name}
Email: {email}
Address: {address}

AI Analysis:
{analysis}
""")

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(msg)
        server.quit()

        print("✅ Email Sent Successfully")

    except Exception as e:
        print("❌ Email Failed:", e)