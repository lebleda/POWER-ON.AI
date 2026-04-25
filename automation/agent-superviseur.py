"""
Agent Superviseur - POWER ON.AI
Surveillance des agents et communication email avec le propriétaire
"""
import csv
import datetime
import logging
import smtplib
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path
from typing import Optional

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

from config import (
    EMAIL_USER,
    EMAIL_PASS,
    SMTP_SERVER,
    SMTP_PORT,
    get_slack_config,
    init_dirs,
    PROSPECTS_INTERESSES_FILE
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)


AGENT_FILES = [
    "agent-commercial.py",
    "agent-creation.py", 
    "agent-analyse.py",
    "agent-patrons.py",
    "agent-suivi.py",
    "agent-recherche.py",
    "agent-learn.py",
    "agent-admin.py"
]


def check_agent_status():
    """Vérifie le statut des agents"""
    agents_status = {}
    
    for agent_file in AGENT_FILES:
        agent_path = Path("automation") / agent_file
        if agent_path.exists():
            mod_time = datetime.datetime.fromtimestamp(agent_path.stat().st_mtime)
            inactive_hours = (datetime.datetime.now() - mod_time).total_seconds() / 3600
            agents_status[agent_file] = {
                'actif': inactive_hours < 24,
                'derniere_execution': mod_time.strftime('%Y-%m-%d %H:%M'),
                'heures_inactif': round(inactive_hours, 1)
            }
        else:
            agents_status[agent_file] = {
                'actif': False,
                'derniere_execution': 'N/A',
                'heures_inactif': 999
            }
    
    return agents_status


def get_system_stats():
    """Récupère les statistiques du système"""
    stats = {
        'agents_actifs': 0,
        'agents_inactifs': 0,
        'projets_en_cours': 0,
        'projets_livres': 0
    }
    
    agents = check_agent_status()
    for agent, status in agents.items():
        if status['actif']:
            stats['agents_actifs'] += 1
        else:
            stats['agents_inactifs'] += 1
    
    if PROSPECTS_INTERESSES_FILE.exists():
        with open(PROSPECTS_INTERESSES_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                statut = row.get('Statut', '').strip()
                if statut in ['cree', 'livre', 'interesse', 'en_cours']:
                    stats['projets_en_cours'] += 1
                if statut == 'livre':
                    stats['projets_livres'] += 1
    
    return stats


def send_email(to_email: str, subject: str, body: str) -> bool:
    """Envoie un email"""
    if not EMAIL_PASS:
        logger.warning("EMAIL_PASS non configuré")
        return False
    
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_USER
        msg['To'] = to_email
        msg['Subject'] = subject
        
        msg.attach(MIMEText(body, 'html', 'utf-8'))
        
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_USER, EMAIL_PASS)
            server.sendmail(EMAIL_USER, to_email, msg.as_string())
        
        logger.info(f"Email envoyé à {to_email}")
        return True
    except Exception as e:
        logger.error(f"Erreur envoi email: {e}")
        return False


def generer_rapport_html():
    """Génère le rapport HTML"""
    stats = get_system_stats()
    agents = check_agent_status()
    
    html = f"""
    <html>
    <body style="font-family: Arial, sans-serif; max-width: 600px; margin: auto;">
        <h2>📊 POWER ON.AI - Rapport Système</h2>
        <p><strong>Date:</strong> {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}</p>
        
        <h3>📈 Statistiques</h3>
        <ul>
            <li>Agents actifs: {stats['agents_actifs']}</li>
            <li>Agents inactifs: {stats['agents_inactifs']}</li>
            <li>Projets en cours: {stats['projets_en_cours']}</li>
            <li>Projets livrés: {stats['projets_livres']}</li>
        </ul>
        
        <h3>🤖 Statut des Agents</h3>
        <table style="border-collapse: collapse; width: 100%;">
            <tr style="background: #f0f0f0;">
                <th style="border: 1px solid #ddd; padding: 8px;">Agent</th>
                <th style="border: 1px solid #ddd; padding: 8px;">Statut</th>
                <th style="border: 1px solid #ddd; padding: 8px;">Inactif</th>
            </tr>
    """
    
    for agent, status in agents.items():
        couleur = "green" if status['actif'] else "red"
        emoji = "✅" if status['actif'] else "⚠️"
        html += f"""
            <tr>
                <td style="border: 1px solid #ddd; padding: 8px;">{agent}</td>
                <td style="border: 1px solid #ddd; padding: 8px; color: {couleur};">{emoji}</td>
                <td style="border: 1px solid #ddd; padding: 8px;">{status['heures_inactif']}h</td>
            </tr>
        """
    
    html += """
        </table>
        <p style="color: #666; margin-top: 20px;">
            Powered by POWER ON.AI
        </p>
    </body>
    </html>
    """
    
    return html


def traiter_commande_email(commande: str) -> str:
    """Traite les commandes reçues par email"""
    commande = commande.upper().strip()
    
    if commande == "RAPPORT":
        return generer_rapport_html()
    
    elif commande == "STATUS":
        agents = check_agent_status()
        retour = "📊 STATUT DES AGENTS:\n\n"
        for agent, status in agents.items():
            etat = "✅" if status['actif'] else "⚠️"
            retour += f"{etat} {agent}: {status['heures_inactif']}h inactif\n"
        return retour
    
    else:
        return "Commande inconnue. Commandes: RAPPORT, STATUS"


def run_superviseur(proprietaire_email: str = "poweronai02@gmail.com"):
    """Lance l'agent superviseur"""
    init_dirs()
    logger.info("Agent Superviseur démarré")
    
    stats = get_system_stats()
    agents = check_agent_status()
    
    for agent, status in agents.items():
        if not status['actif']:
            logger.warning(f"Agent inactif: {agent} ({status['heures_inactif']}h)")
    
    rapport = generer_rapport_html()
    send_email(proprietaire_email, "📊 POWER ON.AI - Rapport Quotidien", rapport)
    
    logger.info("Agent Superviseur terminé")


def run_superviseur_loop():
    """Boucle de surveillance continue"""
    import time
    
    init_dirs()
    logger.info("=" * 50)
    logger.info("Agent Superviseur - Boucle de surveillance")
    logger.info("=" * 50)
    
    while True:
        try:
            maintenant = datetime.datetime.now()
            
            if maintenant.hour == 9 and maintenant.minute == 0:
                run_superviseur()
            
            time.sleep(60)
            
        except KeyboardInterrupt:
            logger.info("Arrêt Agent Superviseur")
            break
        except Exception as e:
            logger.error(f"{e}")
            time.sleep(60)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        if sys.argv[1] == '--loop':
            run_superviseur_loop()
    else:
        run_superviseur()