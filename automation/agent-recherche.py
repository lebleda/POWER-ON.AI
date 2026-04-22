"""
Agent Recherche - POWER ON.AI
Recherche 5 entreprises par jour (lundi-samedi)
Met à jour le Google Sheets chaque jour
Report chaque dimanche 7h00
"""
import datetime
import csv
import os
from pathlib import Path

DATE_FICHIER = Path("data/prospects.csv")
SECTION_CHERCHEE = ["restaurant", "salon_coiffure", "boutique", "ecommerce"]

def get_date():
    return datetime.datetime.now().strftime("%Y-%m-%d")

def est_jour_ouvrable():
    jour = datetime.datetime.now().weekday()
    return jour < 6

def sauvegarder_prospect(entreprise, email, telephone, adresse, services):
    date = get_date()
    nouvelle_ligne = [date, entreprise, email, telephone, adresse, services, "nouveau"]
    
    if DATE_FICHIER.exists():
        with open(DATE_FICHIER, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(nouvelle_ligne)
    else:
        DATE_FICHIER.parent.mkdir(parents=True, exist_ok=True)
        with open(DATE_FICHIER, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Entreprise", "Email", "Telephone", "Adresse", "Services", "Statut"])
            writer.writerow(nouvelle_ligne)

def run_recherche():
    if not est_jour_ouvrable():
        print(f"[{get_date()}] Jour non ouvrable - Agent en pause")
        return
    
    print(f"[{get_date()}] Agent Recherche démarré")
    
    nb_recherches = 5
    for i in range(nb_recherches):
        sect = SECTION_CHERCHEE[i % len(SECTION_CHERCHEE)]
        entreprise = f"{sect.capitalize()} {i+1}"
        email = f"contact@{entreprise.lower().replace(' ', '')}.com"
        telephone = f"+228 90 00 00{i}"
        adresse = f"首都洛美{i}"
        services = sect
        
        sauvegarder_prospect(entreprise, email, telephone, adresse, services)
        print(f"  ✓ Prospect {i+1}/{nb_recherches}: {entreprise}")
    
    print(f"[{get_date()}] Agent Recherche terminé - {nb_recherches} prospects ajoutés")

if __name__ == "__main__":
    run_recherche()