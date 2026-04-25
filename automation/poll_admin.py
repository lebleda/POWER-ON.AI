"""
Lecture Emails Admin - POWER ON.AI
Lit les emails de l'admin et execute les commandes
"""
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

ADMIN_EMAIL = "katosouka5@gmail.com"

def get_admin_emails(max_results=5):
    """Lit les derniers emails de l'admin"""
    try:
        from gmail_api import get_service, get_unread_emails
        
        service = get_service()
        if not service:
            return []
        
        results = service.users().messages().list(
            userId='me',
            labelIds=['INBOX'],
            maxResults=max_results
        ).execute()
        
        emails = []
        for msg in results.get('messages', [])[:max_results]:
            email_data = service.users().messages().get(
                userId='me',
                id=msg['id']
            ).execute()
            
            headers = email_data['payload']['headers']
            from_header = next((h['value'] for h in headers if h['name'] == 'From'), '')
            subject = next((h['value'] for h in headers if h['name'] == 'Subject'), '')
            
            if ADMIN_EMAIL.lower() in from_header.lower():
                body = _get_email_body(email_data)
                
                emails.append({
                    'id': msg['id'],
                    'from': from_header,
                    'subject': subject,
                    'body': body,
                    'snippet': email_data.get('snippet', '')[:100]
                })
        
        return emails
    except Exception as e:
        logger.error(f"{e}")
        return []


def _get_email_body(email_data):
    """Extrait le corps du message"""
    try:
        from base64 import urlsafe_b64decode
        
        parts = email_data.get('payload', {}).get('parts', [])
        if parts:
            for part in parts:
                if part.get('mimeType') == 'text/plain':
                    data = part.get('body', {}).get('data', '')
                    if data:
                        return urlsafe_b64decode(data).decode('utf-8')
        else:
            data = email_data.get('payload', {}).get('body', {}).get('data', '')
            if data:
                return urlsafe_b64decode(data).decode('utf-8')
    except Exception:
        pass
    
    return email_data.get('snippet', '')


def traiter_commandes_admin():
    """Lit et traite les commandes de l'admin"""
    logger.info("Verification emails admin...")

    emails = get_admin_emails(5)

    if not emails:
        logger.info("Aucun email de l'admin")
        return

    logger.info(f"{len(emails)} email(s) de l'admin")

    for email in emails:
        commande = email['subject'] + ' ' + email['body']
        commande_lower = commande.lower()

        logger.info(f"Commande: {email['subject']}")
        
        reponse = _executer_commande(commande_lower)
        
        _envoyer_reponse(email['from'], reponse)
        
        from gmail_api import mark_as_read
        mark_as_read(email['id'])


def _executer_commande(commande):
    """Execute une commande"""
    commande = commande.strip().lower()
    
    if 'rapport' in commande:
        return _generer_rapport()
    
    elif 'client' in commande or 'prospect' in commande:
        return _liste_clients()
    
    elif 'status' in commande:
        return _status_systeme()
    
    elif 'creer' in commande or 'developper' in commande or 'site' in commande:
        return _lancer_creation()
    
    elif 'analyser' in commande or 'analyse' in commande:
        return _analyser()
    
    elif 'contacter' in commande or 'envoyer' in commande:
        return _lancer_commercial()
    
    elif 'deployer' in commande or 'deploiement' in commande:
        return _deployer()
    
    elif 'aide' in commande or 'help' in commande:
        return _aide()
    
    else:
        return f"""Commande non reconnue: "{commande[:50]}..."

Commands disponibles:
• rapport - Rapport du systeme
• clients - Liste des clients
• status - Statut agents
• creer [client] - Developper site
• analyser - Analyse performance
• contacter [client] - Envoyer email
• deployer [client] - Deployer sur Vercel
"""


def _generer_rapport():
    from agent_admin import _generer_rapport_admin
    return _generer_rapport_admin()


def _liste_clients():
    from agent_admin import _liste_clients_admin
    return _liste_clients_admin()


def _status_systeme():
    from agent_admin import _status_systeme
    return _status_systeme()


def _lancer_creation():
    try:
        from agent_creation import run_creation_auto
        run_creation_auto()
        return "Creation lancee! Les sites sont en cours de developpement."
    except Exception as e:
        return f"Erreur creation: {e}"


def _analyser():
    try:
        from agent_learn import analyser_performance
        return analyser_performance()
    except Exception as e:
        return f"Erreur analyse: {e}"


def _lancer_commercial():
    try:
        from agent_commercial import check_and_reply
        check_and_reply()
        return "Verification des reponses clients terminee!"
    except Exception as e:
        return f"Erreur commercial: {e}"


def _deployer():
    try:
        from agent_creation import PROSPECTS_INTERESSES_FILE
        
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            import csv
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Statut', '').strip() == 'cree':
                    nom = row.get('Entreprise', '')
                    if nom and nom != 'En qualification':
                        from deploy_vercel import deploy_projet
                        url = deploy_projet(nom)
                        if url:
                            return f"Deploiement termine: {url}"
        
        return "Tous les sites sont deployes ou en attente."
    except Exception as e:
        return f"Erreur deploiement: {e}"


def _aide():
    return """=== COMMANDES POWER ON.AI ===

Envoyez un email avec une de ces commandes
dans le sujet:

• rapport     - Rapport du systeme
• clients    - Liste des clients
• status     - Statut agents
• creer      - Developper sites prospects
• analyser   - Analyse performance
• contacter  - Verifier reponses clients
• deployer   - Deployer sur Vercel
• aide       - Cette liste
"""


def _envoyer_reponse(to_email, message):
    """Envoie une reponse a l'admin"""
    try:
        from gmail_api import send_email as gmail_send_email
        
        if gmail_send_email(to_email, f"[POWER ON.AI] Reponse", message):
            logger.info("Reponse envoyee")
        else:
            try:
                import smtplib
                from email.mime.text import MIMEText
                from config import get_email_config
                
                config = get_email_config()
                if config['pass']:
                    msg = MIMEText(message, 'plain', 'utf-8')
                    msg['From'] = config['user']
                    msg['To'] = to_email
                    msg['Subject'] = "[POWER ON.AI] Reponse"
                    
                    server = smtplib.SMTP(config['server'], config['port'])
                    server.starttls()
                    server.login(config['user'], config['pass'])
                    server.sendmail(config['user'], to_email, msg.as_string())
                    server.quit()
                    logger.info("Reponse envoyee")
            except Exception as e:
                logger.error(f"{e}")
    except Exception as e:
        logger.error(f"{e}")


if __name__ == "__main__":
    traiter_commandes_admin()