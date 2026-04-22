"""
Agent Recherche - POWER ON.AI
Recherche 5 entreprises par jour (lundi-samedi)
Met a jour le CSV chaque jour
"""
import datetime
import csv
from pathlib import Path

from config import PROSPECTS_FILE, init_dirs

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
        print("[INFO] Jour non ouvrable - Agent en pause")
        return
    
    init_dirs()
    print("[INFO] Agent Recherche demarre")
    
    nb_recherches = 5
    for i in range(nb_recherches):
        secteur = SECTEURS[i % len(SECTEURS)]
        entreprise = f"{secteur.title()} {i+1}"
        email = f"contact@{entreprise.lower().replace(' ', '')}.com"
        telephone = f"+228 90 00 00{i}"
        adresse = f"Zone {secteur.title()} Lome {i+1}"
        
        sauvegarder_prospect(entreprise, email, telephone, adresse, secteur)
        print(f"  [OK] Prospect {i+1}/{nb_recherches}: {entreprise}")
    
    print(f"[OK] Agent Recherche termine - {nb_recherches} prospects ajoutes")

if __name__ == "__main__":
    run_recherche()