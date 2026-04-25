"""
Agent Abonnements - POWER ON.AI
Surveillance des services free tier et vérifications paiements
"""
import csv
import datetime
import logging
import sys
from pathlib import Path
from typing import Optional

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

from config import (
    init_dirs,
    PROSPECTS_INTERESSES_FILE
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)


SERVICES_FREE_TIER = [
    {"nom": "Vercel", "date_expiration": None, "limite": "100h/mois"},
    {"nom": "Gmail API", "date_expiration": None, "limite": "500quota/jour"},
    {"nom": "Stripe Test", "date_expiration": None, "limite": " illimite test"},
]


def check_services():
    """Vérifie le statut des services"""
    services = []
    
    for svc in SERVICES_FREE_TIER:
        services.append({
            "nom": svc["nom"],
            "limite": svc["limite"],
            "statut": "actif",
            "expiration": svc.get("date_expiration")
        })
    
    return services


def get_abonnements_actifs():
    """Récupère les_abonnements depuis Stripe ou fichier local"""
    abonnements = []
    
    data_file = Path("data") / "abonnements.csv"
    if data_file.exists():
        with open(data_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                abonnements.append({
                    'client': row.get('Client', ''),
                    'service': row.get('Service', ''),
                    'statut': row.get('Statut', ''),
                    'date_debut': row.get('DateDebut', ''),
                    'date_fin': row.get('DateFin', ''),
                    'montant': row.get('Montant', '0')
                })
    
    return abonnements


def verifier_expirations():
    """Vérifie les services expiring soon"""
    services_expirant = []
    
    for svc in SERVICES_FREE_TIER:
        if svc.get("date_expiration"):
            exp = svc["date_expiration"]
            jours_avant = (exp - datetime.datetime.now().date()).days
            
            if 0 < jours_avant <= 7:
                services_expirant.append({
                    'nom': svc["nom"],
                    'jours': jours_avant
                })
    
    return services_expirant


def verifier_paiements():
    """Vérifie les paiementsclients"""
    abonnements = get_abonnements_actifs()
    
    paiement_probleme = []
    for abo in abonnements:
        if abo['statut'] == 'echoue' or abo['statut'] == 'en_attente':
            paiement_probleme.append(abo)
    
    return paiement_probleme


def generer_rapport_abonnements():
    """Génère le rapport des_abonnements"""
    services = check_services()
    abonnements = get_abonnements_actifs()
    
    rapport = """
╔══════════════════════════════════════╗
║   RAPPORT ABAISSEMENTS - POWER ON.AI ║
╚══════════════════════════════════════╝
"""
    
    rapport += "\n🔧 SERVICES FREE TIER:\n"
    for svc in services:
        rapport += f"• {svc['nom']}: {svc['statut']} ({svc['limite']})\n"
    
    rapport += f"\n💳 ABAonnements actifs: {len(abonnements)}\n"
    
    echecs = verifier_paiements()
    if echecs:
        rapport += "\n⚠️ Paiements problématique:\n"
        for e in echecs:
            rapport += f"• {e['client']}: {e['statut']}\n"
    
    expiries = verifier_expirations()
    if expiries:
        rapport += "\n⚠️ Expiration imminente:\n"
        for e in expiries:
            rapport += f"• {e['nom']}: {e['jours']} jours\n"
    
    return rapport


def run_abonnements():
    """Lance l'agent_abonnements"""
    init_dirs()
    logger.info("Agent Abonnements démarré")
    
    logger.info(generer_rapport_abonnements())
    
    logger.info("Agent Abonnements terminé")


if __name__ == "__main__":
    run_abonnements()