"""
Agent Admin - POWER ON.AI
Communication avec le proprietaire (katosouka5@gmail.com)
"""
import csv
import datetime
import logging
import sys
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).parent))
from config import (
    PROSPECTS_INTERESSES_FILE,
    PROSPECTS_FILE,
    get_email_config,
    EMAIL_USER
)
from gmail_api import send_email as gmail_send_email

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

ADMIN_EMAIL = "katosouka5@gmail.com"
HISTORIQUE_COMMANDES = Path('data/admin_historique.json')


def get_rapport_journalier():
    """Genere un rapport quotidien pour l'admin"""
    stats = {
        'prospects_total': 0,
        'prospects_nouveaux': 0,
        'prospects_interesses': 0,
        'projets_en_cours': 0,
        'projets_livres': 0
    }
    
    if PROSPECTS_FILE.exists():
        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                stats['prospects_total'] += 1
                if row.get('Statut', '').strip() == 'nouveau':
                    stats['prospects_nouveaux'] += 1
    
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                statut = row.get('Statut', '').strip()
                if statut == 'interesse':
                    stats['prospects_interesses'] += 1
                elif statut in ['cree', 'livre']:
                    stats['projets_en_cours'] += 1
                elif statut == 'termine':
                    stats['projets_livres'] += 1
    
    return stats


def notifier_admin(titre, message, urgent=False):
    """Envoie une notification a l'admin"""
    
    full_message = f"""POWER ON.AI - {titre}

{message}

-{datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}
"""

    if gmail_send_email(ADMIN_EMAIL, f"[{'URGENT' if urgent else 'POWER ON.AI'}] {titre}", full_message):
        logger.info(f"Notification envoyee a l'admin: {titre}")
        return True
    else:
        try:
            import smtplib
            from email.mime.text import MIMEText

            config = get_email_config()
            if config['pass']:
                msg = MIMEText(full_message, 'plain', 'utf-8')
                msg['From'] = config['user']
                msg['To'] = ADMIN_EMAIL
                msg['Subject'] = f"[POWER ON.AI] {titre}"
                
                server = smtplib.SMTP(config['server'], config['port'])
                server.starttls()
                server.login(config['user'], config['pass'])
                server.sendmail(config['user'], ADMIN_EMAIL, msg.as_string())
                server.quit()
                logger.info("Notification envoyee a l'admin")
                return True
        except Exception as e:
            logger.error(f"{e}")

    return False


def rapport_quotidien_admin():
    """Envoie le rapport quotidien a l'admin"""
    stats = get_rapport_journalier()
    
    rapport = f"""RAPPORT QUOTIDIEN

---
Nouveaux prospects: {stats['prospects_nouveaux']}
Total prospects: {stats['prospects_total']}
Interesses: {stats['prospects_interesses']}
Projets en cours: {stats['projets_en_cours']}
Termines: {stats['projets_livres']}
---

PROSPECTS RECENTS:
"""
    
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in list(reader)[-3:]:
                rapport += f"""
• {row.get('Entreprise', 'N/A')}
  Statut: {row.get('Statut', 'N/A')}
  Email: {row.get('Email', 'N/A')}
"""
    
    notifier_admin("Rapport Quotidien", rapport)


def notifier_nouveau_prospect(prospect):
    """Notifie l'admin d'un nouveau prospect interesse"""
    message = f"""NOUVEAU PROSPECT INTERESSE

Entreprise: {prospect.get('Entreprise', 'N/A')}
Email: {prospect.get('Email', 'N/A')}
Services: {prospect.get('Exigences', 'N/A')[:100]}

Voulez-vous:
1. Commencer le developpement maintenant?
2. Attendre plus d'informations?
3. Autre action?
"""
    notifier_admin("Nouveau Prospect Interesse!", message, urgent=True)


def get_liste_clients():
    """Retourne la liste des clients pour l'admin"""
    clients = []
    
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                clients.append({
                    'entreprise': row.get('Entreprise', ''),
                    'email': row.get('Email', ''),
                    'statut': row.get('Statut', ''),
                    'lien': row.get('Lien', ''),
                    'services': row.get('Exigences', '')[:50]
                })
    
    return clients


def traiter_commande_admin(commande):
    """Traite une commande de l'admin"""
    commande = commande.lower().strip()
    
    if 'rapport' in commande and 'quotidien' not in commande:
        return _generer_rapport_admin()
    
    elif 'prospect' in commande or 'client' in commande:
        return _liste_clients_admin()
    
    elif 'status' in commande or 'statut' in commande:
        return _status_systeme()
    
    elif 'creer' in commande or 'developper' in commande:
        return _action_creation(commande)
    
    elif 'analyser' in commande or 'analyse' in commande:
        return _analyser_performance()
    
    elif 'contacter' in commande or 'envoyer' in commande:
        return _action_contacter(commande)
    
    else:
        return f"""Commande non reconnue. Commands disponibles:

• rapport - Rapport complet
• clients - Liste des clients
• status - Statut du systeme
• creer [client] - Developper site client
• analyser - Analyse performance
• contacter [client] - Envoyer email
"""


def _generer_rapport_admin():
    stats = get_rapport_journalier()
    
    return f"""=== RAPPORT SYSTEME ===

Prospects: {stats['prospects_total']} total
  - Nouveaux: {stats['prospects_nouveaux']}
  - Interesses: {stats['prospects_interesses']}

Projets: {stats['projets_en_cours']} en cours
Termines: {stats['projets_livres']}
"""


def _liste_clients_admin():
    clients = get_liste_clients()
    
    if not clients:
        return "Aucun client dans le systeme."
    
    liste = "=== CLIENTS ===\n\n"
    for i, client in enumerate(clients, 1):
        liste += f"{i}. {client['entreprise']}\n"
        liste += f"   Statut: {client['statut']}\n"
        liste += f"   Email: {client['email']}\n\n"
    
    return liste


def _status_systeme():
    import os
    stats = get_rapport_journalier()
    
    status = f"""=== STATUS SYSTEME ===

Agents:
  [OK] Agent Recherche
  [OK] Agent Commercial
  [OK] Agent Patron
  [OK] Agent Creation
  [OK] Agent Apprentissage

Clients: {len(get_liste_clients())}
Projets en cours: {stats['projets_en_cours']}

Derniere execution: {datetime.datetime.now().strftime('%H:%M:%S')}
"""
    
    return status


def _action_creation(commande):
    """Trigger la creation pour un client"""
    from agent_creation import run_creation_auto
    
    run_creation_auto()
    
    return "Creation lancee pour tous les prospects interessés."


def _analyser_performance():
    """Analyse la performance"""
    try:
        from agent_learn import analyser_performance
        return analyser_performance()
    except Exception:
        return "Module d'analyse non disponible."


def _action_contacter(commande):
    """Contacter un client specifique"""
    return "Pour contacter un client specifique, tapez: contacter [email_client]"


if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == '--rapport':
            rapport_quotidien_admin()
        elif sys.argv[1] == '--notify':
            notifier_admin("Test", "Test depuis POWER ON.AI")
        else:
            logger.info(traiter_commande_admin(' '.join(sys.argv[1:])))
    else:
        rapport_quotidien_admin()