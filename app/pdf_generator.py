from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.pdfgen import canvas

def generate_certificate_pdf(student_info):
    # Nom du fichier PDF
    file_name = "certificat_scolarite_avec_infos.pdf"
    c = canvas.Canvas(file_name, pagesize=letter)
    
    # Dimensions de la page
    width, height = letter
    
    # Couleurs et styles
    primary_color = colors.HexColor("#34495E")  # Bleu sombre élégant
    accent_color = colors.HexColor("#E74C3C")  # Rouge élégant
    title_font = "Helvetica-Bold"
    text_font = "Helvetica"

    # Ajouter une bordure décorative
    c.setStrokeColor(primary_color)
    c.setLineWidth(5)
    c.rect(20, 20, width - 40, height - 40, fill=False, stroke=True)

    # Barre supérieure avec un dégradé (simulé avec des rectangles fins)
    for i in range(0, 100):
        c.setFillColor(colors.HexColor(f"#34495E{hex(255 - i * 2)[2:]:>02}"))  # Dégradé bleu
        c.rect(0, height - i, width, 1, stroke=0, fill=1)

    # Titre centré dans la barre
    c.setFont(title_font, 30)
    c.setFillColor(colors.white)
    c.drawCentredString(width / 2, height - 70, "Certificat de Scolarité")

    # Nouveau placement du nom de la faculté
    c.setFont("Helvetica", 16)
    c.setFillColor(colors.white)
    c.drawCentredString(width / 2, height - 95, "Faculté des Sciences et Techniques Marrakech")

    # Cadre principal central avec une ombre légère
    c.setFillColor(colors.white)
    c.setStrokeColor(accent_color)
    c.setLineWidth(2)
    c.roundRect(60, 140, width - 120, height - 260, radius=15, fill=True, stroke=True)

    # Ajouter les informations de l'étudiant dans le cadre
    c.setFont(text_font, 14)
    c.setFillColor(primary_color)
    y_position = height - 240
    line_spacing = 30

    # Afficher chaque information avec un label
    c.drawString(100, y_position, f"Nom complet : {student_info['nom']}")
    c.drawString(100, y_position - line_spacing, f"CNE : {student_info['CNE']}")
    c.drawString(100, y_position - 2 * line_spacing, f"CIN : {student_info['CIN']}")
    c.drawString(100, y_position - 3 * line_spacing, f"Niveau : {student_info['niveau']}")

    # Ligne décorative sous les informations
    c.setStrokeColor(accent_color)
    c.setLineWidth(1.5)
    c.line(80, y_position - 4 * line_spacing - 10, width - 80, y_position - 4 * line_spacing - 10)

    # Mention légale
    c.setFont("Helvetica-Oblique", 12)
    c.setFillColor(primary_color)
    c.drawString(100, y_position - 9 * line_spacing, "Ce certificat est délivré à la demande de l'étudiant(e).")
    c.drawString(100, y_position - 12 * line_spacing, "Il est valable pour l'année académique en cours.")

    # Zone pour le cachet
    c.setFont(text_font, 12)
    c.setFillColor(accent_color)
    c.drawString(100, 100, "Cachet officiel :")
    c.setStrokeColor(accent_color)
    c.roundRect(200, 80, 120, 40, radius=10, fill=False, stroke=True)

    # Signature
    c.setFont(text_font, 12)
    c.setFillColor(primary_color)
    c.drawString(width - 250, 100, "Signature : ____________________")
    c.drawString(width - 250, 80, "Responsable des études")

    # Filigrane (logo ou texte transparent au centre)
    logo_path = "C:/Users/pc/Documents/certificat_generator/logofstg.png"
    try:
        c.drawImage(logo_path, width / 2 - 100, height / 2 - 100, width=200, height=200, mask='auto')
    except:
        c.setFont("Helvetica-Oblique", 50)
        c.setFillColor(colors.lightgrey)
        c.drawCentredString(width / 2, height / 2, "Université")

    # Sauvegarder le fichier PDF
    c.save()

    return file_name
