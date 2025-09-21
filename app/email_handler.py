import imaplib
import email
from email.header import decode_header
import re
import chardet  # Détection de l'encodage

# Connexion à l'email
def connect_to_email():
    email_user = 'exemple@gmail.com'
    app_password = 'code'

    mail = imaplib.IMAP4_SSL("imap.gmail.com", timeout=30)
    mail.login(email_user, app_password)
    return mail

# Récupérer les deux derniers emails
def get_last_two_emails(mail):
    mail.select("inbox")
    status, messages = mail.search(None, "ALL")
    
    if status != "OK":
        print("Impossible de récupérer les emails.")
        return []

    message_numbers = messages[0].split()
    emails_to_fetch = message_numbers[-2:] if len(message_numbers) >= 2 else message_numbers
    
    emails = []
    for num in emails_to_fetch:
        try:
            status, data = mail.fetch(num, "(RFC822)")
            if status != "OK":
                print(f"Erreur lors de la récupération de l'email {num}.")
                continue

            for response_part in data:
                if isinstance(response_part, tuple):
                    msg = email.message_from_bytes(response_part[1])
                    subject, encoding = decode_header(msg["Subject"])[0]
                    if isinstance(subject, bytes):
                        subject = subject.decode(encoding or 'utf-8', errors='ignore')
                    sender = msg.get("From")
                    body = ""

                    if msg.is_multipart():
                        for part in msg.walk():
                            if part.get_content_type() == "text/plain":
                                body = part.get_payload(decode=True)
                                if body:
                                    detected_encoding = chardet.detect(body)
                                    body = body.decode(detected_encoding['encoding'], errors='ignore')
                                break
                    else:
                        body = msg.get_payload(decode=True)
                        if body:
                            detected_encoding = chardet.detect(body)
                            body = body.decode(detected_encoding['encoding'], errors='ignore')

                    emails.append({'subject': subject, 'sender': sender, 'body': body})
        except Exception as e:
            print(f"Erreur lors du traitement de l'email {num}: {e}")
    return emails

# Extraire le CNE de l'email
def extract_cne_from_email(body):
    match = re.search(r'\b[A-Z0-9]{8}\b', body)
    return match.group(0) if match else None
