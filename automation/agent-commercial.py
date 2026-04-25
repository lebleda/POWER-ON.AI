"""
Agent Commercial - POWER ON.AI
Envoie des emails aux prospects
Gere les responses et questions
Cree un PDF quand prospect interesse
"""
import csv
import datetime
import logging
import re
from pathlib import Path
from typing import Optional

from config import (
    PROSPECTS_FILE,
    PROSPECTS_INTERESSES_FILE,
    EMAIL_USER
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

try:
    from gmail_api import send_email as gmail_send_email
    from gmail_api import check_for_responses, reply_to_email
    GMAIL_API = True
except Exception as e:
    GMAIL_API = False
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    from config import get_email_config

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

REPLY_TEMPLATE_INTERESSE = """Objet: Re: {sujet}

Bonjour,

Excellent! Nous sommes ravis que notre proposition vous interesse.

Pour avancer, pourrais-vous me donner plus de details sur :
- Vos besoins specifiques
- Votre budget approximatif
- Votre timeline

Nous preparerons une proposition personnalisee pour vous.

Cordialement,
L'equipe POWER ON.AI"""

REPLY_TEMPLATE_PAS_INTERESSE = """Objet: Re: {sujet}

Bonjour,

Pas de souci, nous restons a votre disposition pour toute future collaboration.

N'hesitez pas a nous contacter si vous avez besoin de nos services.

Cordialement,
L'equipe POWER ON.AI"""

QUALIFICATION_TEMPLATE = """Objet: Re: {sujet}

Bonjour,

Excellent! Nous avons bien recu votre demande.

Pour preparer la meilleure solution, pourriez-vous nous donner quelques details ?

1. *Nom de votre entreprise*
2. *Ville / Quartier*
3. *Vos services principaux* (ex: restaurant, livraison, coiffure, vente...)
4. *Ce que vous souhaitez exactement* (site vitrine, commande en ligne, galerie produits...)

Nous preparons une solution sur-mesure pour vous!

Cordialement,
L'equipe POWER ON.AI"""


def get_prospects_non_contacts() -> list[dict]:
    prospects = []
    if PROSPECTS_FILE.exists():
        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Statut', '').strip() == 'nouveau':
                    prospects.append(row)
    return prospects[:10]


def get_prospects_by_email() -> dict[str, dict]:
    prospects = {}
    if PROSPECTS_FILE.exists():
        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                email = row.get('Email', '').strip().lower()
                if email:
                    prospects[email] = row
    return prospects


def update_statut_prospect(email: str, nouveau_statut: str) -> None:
    email = email.strip().lower()
    lignes = []
    with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get('Email', '').strip().lower() == email:
                row['Statut'] = nouveau_statut
            lignes.append(row)
    
    with open(PROSPECTS_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=lignes[0].keys())
        writer.writeheader()
        writer.writerows(lignes)


def sauvegarder_prospect_interesse(prospect: dict, exigences: str) -> None:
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


def send_email(to_email: str, subject: str, body: str) -> bool:
    if GMAIL_API:
        return gmail_send_email(to_email, subject, body)
    else:
        try:
            config = get_email_config()
            if not config['pass']:
                logger.warning("Email non envoye - mot de passe non configure")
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
            logger.error(f"Erreur envoi email: {e}")
            return False


def run_commercial() -> None:
    logger.info(f"Agent Commercial demarre")
    logger.info(f"Gmail API: {'Actif' if GMAIL_API else 'Inactif'}")

    prospects = get_prospects_non_contacts()
    logger.info(f"{len(prospects)} prospects a contacter")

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
            logger.info(f"Email envoye a {nom_entreprise}")

    logger.info(f"Agent Commercial termine")


def check_and_reply() -> None:
    if not GMAIL_API:
        logger.info("Gmail API non actif - impossible de verifier les reponses")
        return

    logger.info("Verification des reponses...")

    responses = check_for_responses()
    prospects = get_prospects_by_email()

    logger.info(f"{len(responses)} reponses detectees")

    for resp in responses:
        from_email = resp['from']
        message = resp['message']
        message_id = resp['id']

        logger.info(f"Reponse de: {from_email}")
        logger.info(f"Sujet: {resp['subject']}")
        
        found_prospect = None
        for email, prospect in prospects.items():
            if email in from_email.lower():
                found_prospect = prospect
                break
        
        if found_prospect:
            if any(word in message.lower() for word in ['interesse', 'oui', 'ok', 'je veux', 'interested', 'yes', 'bien', 'super']):
                sauvegarder_prospect_interesse(found_prospect, message)
                update_statut_prospect(found_prospect.get('Email', ''), "interesse")
                
                reply = REPLY_TEMPLATE_INTERESSE.format(sujet=resp['subject'])
                reply_to_email(message_id, reply)
                print(f"  [STAR] Prospect interesse: {found_prospect.get('Entreprise')}")
            else:
                reply = REPLY_TEMPLATE_PAS_INTERESSE.format(sujet=resp['subject'])
                reply_to_email(message_id, reply)
                update_statut_prospect(found_prospect.get('Email', ''), "repondu")
                print(f"  [OK] Reponse traitee")
        else:
            if any(word in message.lower() for word in ['interesse', 'oui', 'ok', 'je veux', 'interested', 'yes', 'bien', 'super', 'service', 'aide', 'help']):
                import re
                email_match = re.search(r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}', from_email)
                prospect_email = email_match.group(0) if email_match else from_email.split('<')[1].split('>')[0] if '<' in from_email else from_email
                
                sauvegarder_prospect_interesse({
                    'Entreprise': 'En qualification',
                    'Email': prospect_email,
                    'Telephone': '',
                    'Adresse': ''
                }, message)
                reply = QUALIFICATION_TEMPLATE.format(sujet=resp['subject'])
                reply_to_email(message_id, reply)
                print(f"  [?] Demande qualification envoyee")
            else:
                import re
                if 'qualification' in resp['subject'].lower() or _est_reponse_qualification(message):
                    info = _parser_reponse_qualification(message, from_email)
                    if info:
                        mettre_a_jour_prospect_qualifie(info)
                        reply = f"Merci pour ces informations!\n\nResume:\n- Entreprise: {info.get('entreprise', 'N/A')}\n- Services: {info.get('services', 'N/A')}\n\nNous preparons votre site des maintenant!"
                        reply_to_email(message_id, reply)
                        print(f"  [OK] Qualification terminee: {info.get('entreprise', 'Unknown')}")
                        
                        try:
                            from agent_admin import notifier_nouveau_prospect
                            notifier_nouveau_prospect({
                                'Entreprise': info.get('entreprise', 'Unknown'),
                                'Email': info.get('email', ''),
                                'Exigences': info.get('services', '') + ' ' + info.get('description', '')
                            })
                        except Exception:
                            pass
                    else:
                        reply = "Merci pour votre reponse. Nous avons bien recu les informations."
                        reply_to_email(message_id, reply)
                        print(f"  [OK] Reponse recue")
                else:
                    reply = REPLY_TEMPLATE_PAS_INTERESSE.format(sujet=resp['subject'])
                    reply_to_email(message_id, reply)
                    print(f"  [OK] Nouvelle reponse non-interessee")


def _est_reponse_qualification(message):
    keywords = ['nom', 'entreprise', 'ville', 'budget', 'service', 'restaurant', 'boutique', 'coiffure']
    return any(word in message.lower() for word in keywords)


def _parser_reponse_qualification(message, from_email):
    import re
    info = {'email': '', 'entreprise': '', 'ville': '', 'services': '', 'budget': '', 'description': ''}
    
    email_match = re.search(r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}', from_email)
    info['email'] = email_match.group(0) if email_match else ''
    
    lignes = message.split('\n')
    for i, ligne in enumerate(lignes):
        ligne_clean = ligne.strip()
        if not ligne_clean:
            continue
        
        if re.match(r'^[1-5][\.\)]', ligne_clean):
            if i + 1 < len(lignes):
                next_ligne = lignes[i + 1].strip()
                if re.match(r'^[A-Z]', next_ligne) and len(next_ligne) > 2:
                    contenu = next_ligne
                else:
                    contenu = ligne_clean.split(')', 1)[-1].strip()
                    if i + 2 < len(lignes) and not re.match(r'^[1-5][\.\)]', lignes[i + 2]):
                        contenu += ' ' + next_ligne
                ligne_clean = contenu
        
        ligne_lower = ligne_clean.lower()
        
        if 'entreprise' in ligne_lower or 'nom' in ligne_lower:
            info['entreprise'] = ligne_clean.split(')', 1)[-1].strip() if ')' in ligne_clean else ligne_clean.split(':', 1)[-1].strip()
        elif 'ville' in ligne_lower or 'quartier' in ligne_lower or 'adresse' in ligne_lower:
            info['ville'] = ligne_clean.split(')', 1)[-1].strip() if ')' in ligne_clean else ligne_clean.split(':', 1)[-1].strip()
        elif 'service' in ligne_lower and ('principal' in ligne_lower or 'offre' in ligne_lower):
            info['services'] = ligne_clean.split(')', 1)[-1].strip() if ')' in ligne_clean else ligne_clean.split(':', 1)[-1].strip()
        elif 'budget' in ligne_lower:
            budget = re.search(r'\$?\d+', ligne_clean)
            if budget:
                info['budget'] = budget.group(0)
        elif 'restaurant' in ligne_lower or 'bar' in ligne_lower or 'livraison' in ligne_lower:
            if not info['services']:
                info['services'] = ligne_clean
        
        if not info['description']:
            if len(ligne_clean) > 20 and len(ligne_clean) < 200:
                if re.match(r'^[A-Z]', ligne_clean):
                    info['description'] = ligne_clean
    
    info['description'] = message[:500]
    
    return info if info['entreprise'] or info['services'] else None


def mettre_a_jour_prospect_qualifie(info):
    from config import PROSPECTS_INTERESSES_FILE
    
    email = info.get('email', '')
    lignes = []
    trouve = False
    
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Email', '').strip().lower() == email.lower():
                    row['Entreprise'] = info.get('entreprise', row.get('Entreprise', ''))
                    row['Statut'] = 'interesse'
                    if info.get('services'):
                        row['Exigences'] = f"{info.get('services', '')} - {info.get('description', '')}"
                    trouve = True
                lignes.append(row)
    
    if trouve:
        with open(PROSPECTS_INTERESSES_FILE, 'w', newline='', encoding='utf-8') as f:
            fieldnames = list(lignes[0].keys()) if lignes else ["Date", "Entreprise", "Email", "Telephone", "Adresse", "Exigences", "Statut", "Lien"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(lignes)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        if sys.argv[1] == "--check":
            check_and_reply()
        else:
            run_commercial()
    else:
        run_commercial()