import smtplib
import os
from dotenv import load_dotenv
load_dotenv()
EMAIL_HOST=os.getenv("EMAIL_HOST")
EMAIL_PORT=int(os.getenv("EMAIL_PORT"))
EMAIL_USER=os.getenv("EMAIL_USER")
EMAIL_PASSWORD=os.getenv("EMAIL_PASSWORD")

recipients=[
    "archanaacchanapalli@gmail.com",
    "shireeshanare@gmail.com",
    "harshiyachagalamarry@gmail.com",
    "swathikbrm@gmail.com",
    "nagavarisuneetha@gmail.com",
    "harathivallapu@gmail.com",
    "dasariaishwarya47@gmail.com",
    "kalyani.chpg112@gmail.com",
    "mithaigirianju@gmail.com"
]
message="""Subject:Checking on YOU
Hello,

This is your friend Bhavitha

How are you ?

Are u eating well

Be safe and be healthy

Sweater veskodam marchipoku

Regards,
Bhavitha
chinthakuntabhavitha@gmail.com
"""
server=smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
server.starttls()
server.login(EMAIL_USER, EMAIL_PASSWORD)
for receiver in recipients:
    server.sendmail(
        EMAIL_USER,
        receiver,
        message
    )
    print(f"Email sent successfully to {receiver}")
server.quit()



