import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.mime.text import MIMEText

def send_email_with_certificate(student_email, attachment_path):
    from_email = 'exemple@gmail.com'
    app_password = 'code'

    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = student_email
    msg['Subject'] = "Votre certificat de scolarité"
    body = MIMEText("Veuillez trouver ci-joint votre certificat de scolarité.", 'plain')
    msg.attach(body)

    with open(attachment_path, "rb") as attachment:
        part = MIMEBase('application', 'octet-stream')
        part.set_payload(attachment.read())
        encoders.encode_base64(part)
        part.add_header('Content-Disposition', 'attachment; filename="certificat_scolarite.pdf"')
        msg.attach(part)

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(from_email, app_password)
    server.sendmail(from_email, student_email, msg.as_string())
    server.quit()
