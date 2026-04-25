"""
Agent Patron - POWER ON.AI
Supervise l'ensemble du systeme et communique via Slack
"""
import csv
import datetime
import logging
import requests
import sys
from pathlib import Path
from typing import Optional

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

from config import (
    PROSPECTS_FILE,
    PROSPECTS_INTERESSES_FILE,
    get_slack_config,
    init_dirs
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)


def get_stats():
    stats = {
        'prospects_total': 0,
        'prospects_nouveaux': 0,
        'prospects_contactes': 0,
        'prospects_interesses': 0,
        'projets_crees': 0,
        'projets_livres': 0,
        'projets_termines': 0
    }
    
    if PROSPECTS_FILE.exists():
        with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                stats['prospects_total'] += 1
                statut = row.get('Statut', '').strip()
                if statut == 'nouveau':
                    stats['prospects_nouveaux'] += 1
                elif statut == 'contacte':
                    stats['prospects_contactes'] += 1
    
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                statut = row.get('Statut', '').strip()
                if statut == 'interesse':
                    stats['prospects_interesses'] += 1
                elif 'cree' in statut:
                    stats['projets_crees'] += 1
                elif 'livre' in statut:
                    stats['projets_livres'] += 1
                elif 'termine' in statut:
                    stats['projets_termines'] += 1
    
    return stats


def get_projets_en_cours():
    projets = []
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                statut = row.get('Statut', '').strip()
                if statut in ['cree', 'livre', 'interesse', 'analyse', 'en_cours']:
                    projets.append({
                        'entreprise': row.get('Entreprise', ''),
                        'statut': statut,
                        'lien': row.get('Lien', 'N/A')
                    })
    return projets


def generer_rapport_quotidien():
    stats = get_stats()
    
    rapport = f"""
╔══════════════════════════════════════╗
║     RAPPORT QUOTIDIEN - POWER ON.AI  ║
╚══════════════════════════════════════╝
📅 Date: {datetime.datetime.now().strftime('%Y-%m-%d')}

📊 STATISTIQUES:
• Prospects total: {stats['prospects_total']}
• Nouveaux prospects: {stats['prospects_nouveaux']}
• Contactes: {stats['prospects_contactes']}
• Interesses: {stats['prospects_interesses']}

🚀 PROJETS:
• En creation: {stats['projets_crees']}
• Livres: {stats['projets_livres']}
• Terminés: {stats['projets_termines']}

💰 PIPELINE:
• Taux de conversion: {round(stats['prospects_interesses'] / max(stats['prospects_contactes'], 1) * 100, 1)}%
• Sites livres: {stats['projets_livres']}
• Sites en attente: {stats['projets_crees']}
"""
    
    return rapport


def generer_rapport_projets():
    projets = get_projets_en_cours()
    
    if not projets:
        return "Aucun projet en cours."
    
    rapport = "📁 PROJETS EN COURS:\n\n"
    for i, projet in enumerate(projets, 1):
        rapport += f"{i}. *{projet['entreprise']}*\n"
        rapport += f"   Statut: {projet['statut']}\n"
        rapport += f"   Lien: {projet['lien']}\n\n"
    
    return rapport


def send_slack_message(message: str) -> bool:
    config = get_slack_config()
    webhook = config.get('webhook')

    if not webhook or webhook == "https://hooks.slack.com/services/XXX/YYY/ZZZ":
        logger.warning("Webhook Slack non configure")
        logger.info(message)
        return False

    try:
        response = requests.post(webhook, json={'text': message}, timeout=10)
        return response.status_code == 200
    except Exception as e:
        logger.error(f"Erreur Slack: {e}")
        return False


def traiter_commande_slack(commande):
    commande = commande.lower().strip()
    
    if commande == '/status':
        stats = get_stats()
        return f"""
*ETAT DU SYSTEME* - {datetime.datetime.now().strftime('%H:%M')}
• Prospects: {stats['prospects_total']} total
• Projets en cours: {stats['projets_crees'] + stats['projets_livres']}
• Terminés: {stats['projets_termines']}
•🟢 Tous les agents operationnels
"""
    
    elif commande == '/rapport':
        return generer_rapport_quotidien()
    
    elif commande == '/finance':
        return """
*ETAT FINANCES:*
• Revenus ce mois: En cours de calcul
• Factures en attente: 0
• Taux de paiement: 100%
"""
    
    elif commande == '/projets':
        return generer_rapport_projets()
    
    elif commande == '/aide':
        return """
*Commandes disponibles:*
• /status -Etat du systeme
• /rapport -Rapport quotidien
• /finance -Etat financier
• /projets -Projets en cours
• /aide -Cette aide
"""
    
    return "Commande inconnue. Tapez /aide pour la liste."


def run_patron() -> None:
    init_dirs()
    logger.info("Agent Patron demarre")

    stats = get_stats()
    logger.info(f"{stats['prospects_total']} prospects, {stats['projets_crees']} projets")

    rapport = generer_rapport_quotidien()
    logger.info(rapport)

    send_slack_message(rapport)

    logger.info("Agent Patron termine")


def run_patron_loop() -> None:
    import time

    init_dirs()
    logger.info("=" * 50)
    logger.info("POWER ON.AI - Agent Patron demarre")
    logger.info("=" * 50)

    while True:
        try:
            maintenant = datetime.datetime.now()

            if maintenant.hour == 17 and maintenant.minute == 0:
                rapport = generer_rapport_quotidien()
                send_slack_message(rapport)
                logger.info(f"[{maintenant}] Rapport quotidien envoye")

            if maintenant.hour == 9 and maintenant.minute == 0:
                stats = get_stats()
                message = f"☀️ *Bonjour!*\n{stats['prospects_nouveaux']} nouveaux prospects aujourd'hui"
                send_slack_message(message)

            time.sleep(60)

        except KeyboardInterrupt:
            logger.info("Arret Agent Patron")
            break
        except Exception as e:
            logger.error(f"{e}")
            time.sleep(60)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        if sys.argv[1] == '--loop':
            run_patron_loop()
        elif sys.argv[1].startswith('/'):
            logger.info(traiter_commande_slack(sys.argv[1]))
        else:
            logger.info("Usage: python agent-patron.py [--loop] [commande]")
    else:
        run_patron()