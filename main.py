from app.email_handler import connect_to_email, get_last_two_emails, extract_cne_from_email
from app.mongo_handler import find_student_by_cne
from app.pdf_generator import generate_certificate_pdf
from app.email_sender import send_email_with_certificate

def main():
    print("Démarrage de l'application...")
    mail = connect_to_email()
    emails = get_last_two_emails(mail)

    for email_data in emails:
        subject = email_data['subject']
        sender = email_data['sender']
        body = email_data['body']

        print(f"Email reçu : Sujet - {subject}, Expéditeur - {sender}")

        cne = extract_cne_from_email(body)
        if cne:
            print(f"CNE détecté : {cne}")
            student = find_student_by_cne(cne)
            if student:
                pdf_path = generate_certificate_pdf(student)
                send_email_with_certificate(sender, pdf_path)
                print(f"Certificat envoyé à {sender}")
            else:
                print(f"Aucun étudiant trouvé pour le CNE : {cne}")
        else:
            print("Aucun CNE détecté dans cet email.")

    print("Traitement terminé.")

if __name__ == "__main__":
    main()
