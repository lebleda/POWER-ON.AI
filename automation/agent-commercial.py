"""
Agent Commercial - POWER ON.AI
Envoie des emails aux prospects
Gere les responses et questions
Cree un PDF quand prospect interesse
"""

import smtplib
import csv
import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pathlib import Path

from config import (
    PROSPECTS_FILE,
    PROSPECTS_INTERESSES_FILE,
    get_email_config,
    EMAIL_USER
)

EMAIL_TEMPLATE = """Objet: {nom_entreprise} - Proposition de collaboration

Bonjour {prenom},

J'ai decouvert votre entreprise {nom_entreprise} et je suis tres interesse par vos services.

Nous sommes POWER ON.AI, une entreprise specialisee dans :
- Creation de sites web et applications
- IA et automatisation
- Marketing digital

Nous avons remarque que vous n'avez pas de presence en ligne optimale.
Nous pouvons vous aider a :
✓ Augmenter votre visibilite
✓ Automatiser vos processus
✓ Gagner plus de clients

Offre speciale : 1 mois gratuit si paiement >= $10
Garantie satisfait ou rembourse

Interesse ? Repondez a ce mail pour en discuter.

Cordialement,
L'equipe POWER ON.AI
{email}"""

def get_prospects_non_contacts():
    prospects = []
    if PROSPECTS_FILE.exists():
        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Statut', '').strip() == 'nouveau':
                    prospects.append(row)
    return prospects[:10]

def update_statut_prospect(email, nouveau_statut):
    lignes = []
    with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get('Email', '').strip() == email:
                row['Statut'] = nouveau_statut
            lignes.append(row)
    
    with open(PROSPECTS_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=lignes[0].keys())
        writer.writeheader()
        writer.writerows(lignes)

def sauvegarder_prospect_interesse(prospect, exigences):
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    file_exists = PROSPECTS_INTERESSES_FILE.exists()
    
    with open(PROSPECTS_INTERESSES_FILE, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Date", "Entreprise", "Email", "Telephone", "Adresse", "Exigences", "Statut"])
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
        config = get_email_config()
        
        if not config['pass']:
            print("  [WARN] Email non envoye - mot de passe non configure")
            return False
        
        msg = MIMEMultipart()
        msg['From'] = config['user']
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        server = smtplib.SMTP(config['server'], config['port'])
        server.starttls()
        server.login(config['user'], config['pass'])
        server.sendmail(config['user'], to_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        print(f"  [ERROR] Erreur envoi email: {e}")
        return False

def run_commercial():
    print(f"[{datetime.datetime.now()}] Agent Commercial demarre")
    
    prospects = get_prospects_non_contacts()
    print(f"  {len(prospects)} prospects a contacter")
    
    for prospect in prospects[:10]:
        nom_entreprise = prospect.get('Entreprise', 'Entreprise')
        email = prospect.get('Email', '')
        
        email_content = EMAIL_TEMPLATE.format(
            prenom="Monsieur",
            nom_entreprise=nom_entreprise,
            email=EMAIL_USER
        )
        
        if send_email(email, f"{nom_entreprise} - Proposition", email_content):
            update_statut_prospect(email, "contacte")
            print(f"  [OK] Email envoye a {nom_entreprise}")
        
    print(f"[{datetime.datetime.now()}] Agent Commercial termine")

def handle_reponse(email, message):
    if "interesse" in message.lower() or "oui" in message.lower():
        prospects = get_prospects_non_contacts()
        for p in prospects:
            if p.get('Email', '') == email:
                sauvegarder_prospect_interesse(p, message)
                print(f"  [STAR] Nouveau prospect interesse: {p.get('Entreprise')}")
                update_statut_prospect(email, "interesse")
                return
    update_statut_prospect(email, "repondu")

if __name__ == "__main__":
    run_commercial()