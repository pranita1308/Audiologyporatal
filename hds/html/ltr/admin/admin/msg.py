#!C:/Python312/python.exe

import cgi
import cgitb
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

cgitb.enable()

form = cgi.FieldStorage()
recipient = form.getvalue("email")
subject = form.getvalue("subject")
message_body = form.getvalue("amess")

# Email credentials
sender_email = "sudhirsarpata@gmail.com"
sender_password = "CSK1110182123"

# SMTP server details (example: Gmail)
smtp_server = "smtp.gmail.com"
smtp_port = 587

def send_email(recipient, subject, message_body):
    try:
        # Create message container
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = recipient
        msg["Subject"] = subject

        # Attach message body
        msg.attach(MIMEText(message_body, "plain"))

        # Set up the SMTP server
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Secure the connection
        server.login(sender_email, sender_password)

        # Send the email
        server.sendmail(sender_email, recipient, msg.as_string())
        server.quit()

        return "Email sent successfully!"
    except Exception as e:
        return f"Failed to send email. Error: {str(e)}"

# CGI response header
print("Content-type: text/html\n")

# Send email and display result
result = send_email(recipient, subject, message_body)
print(f"<html><body><h2>{result}</h2></body></html>")
