# Certificat Generator

Cette application permet de récupérer les emails contenant des demandes de certificat, d'extraire le CNE de l'étudiant, de vérifier dans la base de données MongoDB si l'étudiant existe, puis de lui envoyer un certificat scolaire en pièce jointe par email.

## Prérequis

1. Installer les dépendances via pip :
   pip install -r requirements.txt

2. Configurer un compte Gmail avec l'accès aux applications moins sécurisées activé (en générant un mot de passe d'application).

3. Configurer une base de données MongoDB avec une collection `etudiants` contenant des documents avec les informations des étudiants.

## Fichiers

- `app/email_handler.py` : Gestion des emails entrants.
- `app/mongo_handler.py` : Accès et gestion de la base de données MongoDB.
- `app/pdf_generator.py` : Génération de certificat en PDF.
- `app/email_sender.py` : Envoi d'emails avec pièce jointe.
- `main.py` : Fichier principal pour exécuter l'application.

## Exécution

Pour exécuter l'application, il suffit de lancer le fichier `main.py` :
python main.py

Cela va récupérer les emails, traiter les demandes de certificat et envoyer les certificats.
