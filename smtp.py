'''import smtplib
from email.message import EmailMessage
sender = "kakaravarshini@gmail.com"
password = "kucc fkrw roux gmxz"
msg = EmailMessage()
msg['Subject'] = "Registration"
msg['From'] = sender
msg['To'] = "chirlasangeetha9@gmail.com"
msg.set_content("Registration Successful")
server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(sender, password)
server.send_message(msg)
server.quit()'''


