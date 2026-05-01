import smtplib
import csv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

EMAIL = "pruebaspython44@gmail.com"
PASSWORD = "lxftwwjumdsmfsjr"

with open(r"C:\Users\AGUSTIN\Desktop\Trabajos\email-automator\contacts.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    contacts = list(reader)

for contact in contacts:
    name = contact["Name"]
    recipient = contact["Email"]
    
    msg = MIMEMultipart()
    msg["From"] = EMAIL
    msg["To"] = recipient
    msg["Subject"] = "Test email from Python"
    body = f"Hello {name}! This is an automated email sent with Python."
    msg.attach(MIMEText(body, "plain"))
    
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.sendmail(EMAIL, recipient, msg.as_string())
        print(f"Email sent to: {name} — {recipient}")

print("All emails sent!")