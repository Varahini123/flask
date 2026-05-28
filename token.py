import random
import smtplib
from email.message import EmailMessage
username=input('Enter user name: ')
otp=random.randint(1000,9999)
str_otp=str(otp)
print('OTP Sucessfully sent to the mail')
sender = "kakaravarshini@gmail.com"
password = "kucc fkrw roux gmxz"
msg = EmailMessage()
msg['Subject'] = "Registration"
msg['From'] = sender
msg['To'] = "chirlasangeetha9@gmail.com"
msg.set_content(str_otp)
server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(sender, password)
server.send_message(msg)
server.quit()