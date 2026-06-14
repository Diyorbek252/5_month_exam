import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
import os

load_dotenv()

def send_mail(sender : str,
              password:str,
              receiver:str,
              subject:str,
              body:str):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = receiver
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com",465) as server:
        server.login(sender,password)
        server.send_message(msg)
        print('Send email')


send_mail(
    sender=os.getenv('kamilovdiyorbek1@gmail.com'),
    password= os.getenv('email_app_password'),
    receiver=os.getenv('kamilovabrorbek252@gmail.com'),
    subject="5-oy exam",
    body="Imtixon topshiriqlari bajarildi va GitHubga yuklandi"
)



