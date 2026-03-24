import smtplib
from email.mime.text import MIMEText


msg = MIMEText("helloworld('print')")

msg["Subject"] = "Test" 
msg["From"] = "xxloremipsumdolorsitametxx@gmail.com"
msg["To"] = "maryp0924@gmail.com"

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login("xxloremipsumdolorsitametxx@gmail.com","xixs wcqu wmst cmcs")
    server.send_message(msg)































