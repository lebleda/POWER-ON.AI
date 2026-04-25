"""
Agent Recherche - POWER ON.AI
Recherche 5 entreprises par jour (lundi-samedi)
Met a jour le CSV chaque jour
"""
import csv
import datetime
import logging
from pathlib import Path

from config import PROSPECTS_FILE, init_dirs

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

SECTEURS = ["restaurant", "salon_coiffure", "boutique", "ecommerce"]

def get_date():
    return datetime.datetime.now().strftime("%Y-%m-%d")

def est_jour_ouvrable():
    jour = datetime.datetime.now().weekday()
    return jour < 6

def sauvegarder_prospect(entreprise, email, telephone, adresse, services):
    date = get_date()
    nouvelle_ligne = [date, entreprise, email, telephone, adresse, services, "nouveau"]
    
    file_exists = PROSPECTS_FILE.exists()
    
    with open(PROSPECTS_FILE, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Date", "Entreprise", "Email", "Telephone", "Adresse", "Services", "Statut"])
        writer.writerow(nouvelle_ligne)

def run_recherche():
    if not est_jour_ouvrable():
        logger.info("Jour non ouvrable - Agent en pause")
        return

    init_dirs()
    logger.info("Agent Recherche demarre")

    nb_recherches = 5
    for i in range(nb_recherches):
        entreprise = f"Entreprise_{i+1}"
        sauvegarder_prospect(entreprise, f"contact{i+1}@exemple.com", "", "", "Service")
        logger.info(f"Prospect {i+1}/{nb_recherches}: {entreprise}")

    logger.info(f"Agent Recherche termine - {nb_recherches} prospects ajoutes")

if __name__ == "__main__":
    run_recherche()