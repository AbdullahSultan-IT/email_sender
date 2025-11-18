import smtplib, ssl


def send_email(message):
    host = "smtp.gmail.com"
    port = 465          
    username = "abodisaudi54@gmail.com"
    password = "warfppvxwcovuqyv"
    receiver = "abodisaudi54@gmail.com"
    context = ssl._create_unverified_context()  # هنا التغيير
    
    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)

send_email("hello this is a test email from python")