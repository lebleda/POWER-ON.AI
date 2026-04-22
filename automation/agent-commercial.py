"""
Agent Commercial - POWER ON.AI
Envoie des emails aux prospects du Sheets
Handle les reponses et questions
Cree un PDF quand prospect interesse
"""

import smtplib
import csv
import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pathlib import Path

DATE_FICHIER = Path("data/prospects.csv")
PROSPECTS_INTERESSES = Path("data/prospects-interesses.csv")
EMAILEntreprise = "poweronai02@gmail.com"

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

EMAIL_TEMPLATE = """Objet: {nom_entreprise} - Proposition de collaboration

Bonjour {prenom},

J'ai découvert votre entreprise {nom_entreprise} et je suis très intéressé par vos services.

Nous sommes POWER ON.AI, une entreprise spécialisée dans :
- Création de sites web et applications
- IA et automatisation
- Marketing digital

Nous avons remarqué que vous n'avez pas de présence en ligne optimale.
Nous pouvons vous aider à :
✓ Augmenter votre visibilité
✓ Automatiser vos processus
✓ Gagner plus de clients

offre spéciale : 1 mois gratuit si paiement >= $10
Garantie satisfait ou remboursé

Intéressé ? Respondons à ce mail pour en discuter.

Cordialement,
L'équipe POWER ON.AI
{email}"""

def get_prospects_non_contacts():
    prospects = []
    if DATE_FICHIER.exists():
        with open(DATE_FICHIER, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Statut', '').strip() == 'nouveau':
                    prospects.append(row)
    return prospects[:10]

def update_statut_prospect(email, nouveau_statut):
    lignes = []
    with open(DATE_FICHIER, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get('Email', '').strip() == email:
                row['Statut'] = nouveau_statut
            lignes.append(row)
    
    with open(DATE_FICHIER, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=lignes[0].keys())
        writer.writeheader()
        writer.writerows(lignes)

def sauvegarder_prospect_interesse(prospect, exigences):
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    with open(PROSPECTS_INTERESSES, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            date,
            prospect.get('Entreprise', ''),
            prospect.get('Email', ''),
            prospect.get('Telephone', ''),
            prospect.get('Adresse', ''),
            exigences,
            'interesse'
        ])

def send_email(to_email, subject, body):
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAILEntreprise
        msg['To'] = to_email
        msg['Subject'] = subject
        
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAILEntreprise, "VOTRE_MOT_DE_PASSE")
        server.sendmail(EMAILEntreprise, to_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        print(f"Erreur envoi email: {e}")
        return False

def run_commercial():
    print(f"[{datetime.datetime.now()}] Agent Commercial démarré")
    
    prospects = get_prospects_non_contacts()
    print(f"  {len(prospects)} prospects à contacter")
    
    for prospect in prospects[:10]:
        nom_entreprise = prospect.get('Entreprise', 'Entreprise')
        email = prospect.get('Email', '')
        
        email_content = EMAIL_TEMPLATE.format(
            prenom="Monsieur",
            nom_entreprise=nom_entreprise,
            email=EMAILEntreprise
        )
        
        if send_email(email, f"{nom_entreprise} - Proposition", email_content):
            update_statut_prospect(email, "contacte")
            print(f"  ✓ Email envoyé à {nom_entreprise}")
        
    print(f"[{datetime.datetime.now()}] Agent Commercial terminé")

def handle_reponse(email, message):
    if "intéressé" in message.lower() or "oui" in message.lower():
        prospects = get_prospects_non_contacts()
        for p in prospects:
            if p.get('Email', '') == email:
                sauvegarder_prospect_interesse(p, message)
                print(f"  ★ Nouveau prospect intéressé: {p.get('Entreprise')}")
                return
    update_statut_prospect(email, "repondu")

if __name__ == "__main__":
    run_commercial()