"""
Agent Suivi - POWER ON.AI
Gestion des projets et suivi client
"""

import csv
import datetime
from pathlib import Path

DATE_FICHIER = Path("data/prospects.csv")
PROJETS_EN_COURS = []

def get_projets():
    projets = []
    if DATE_FICHIER.exists():
        with open(DATE_FICHIER, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get('Statut') in ['analyse', 'termine', 'en_dev']:
                    projets.append(row)
    return projets

def generer_rapport():
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    projets = get_projets()
    
    rapport = f"""# Rapport de Suivi - {date}

## Projets en Cours
"""
    for p in projets:
        rapport += f"""
- {p.get('Entreprise')} - {p.get('Statut')}
  Email: {p.get('Email')}
  Services: {p.get('Services')}
"""
    rapport += f"""
---
Total: {len(projets)} projets
"""
    return rapport

def run_suivi():
    print(f"[{datetime.datetime.now()}] Agent Suivi demarre")
    rapport = generer_rapport()
    print(rapport)
    print(f"[{datetime.datetime.now()}] Agent Suivi termine")
    return rapport

if __name__ == "__main__":
    run_suivi()