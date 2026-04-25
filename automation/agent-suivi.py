#!/usr/bin/env python3
"""
Agent de Suivi Commercial
Gère les relances automatiques des prospects
"""

import csv
from datetime import datetime, timedelta
from pathlib import Path

class AgentSuivi:
    def __init__(self):
        self.data_dir = Path("data")
        self.log_file = self.data_dir / "suivi.csv"
        self.init_log()
    
    def init_log(self):
        if not self.log_file.exists():
            with open(self.log_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([
                    "prospect_id", "nom_entreprise", "email", "derniere_action",
                    "date_derniere_action", "statut", "relances_envoyees", 
                    "prochain_relance", "notes"
                ])
    
    def charger_prospects(self):
        prospects = []
        prospects_file = self.data_dir / "prospects-interesses.csv"
        if prospects_file.exists():
            with open(prospects_file, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    prospects.append(row)
        return prospects
    
    def calculer_prochaine_relance(self, statut, relances):
        """Calcule la date de prochaine relance"""
        aujourdhui = datetime.now()
        
        if statut == "en_attente":
            if relances == 0:
                return aujourdhui + timedelta(days=3)
            elif relances == 1:
                return aujourdhui + timedelta(days=7)
            else:
                return aujourdhui + timedelta(days=14)
        elif statut == "devis_envoye":
            return aujourdhui + timedelta(days=3)
        elif statut == "negociation":
            return aujourdhui + timedelta(days=7)
        else:
            return None
    
    def ajouter_suivi(self, prospect, action, statut="en_attente"):
        aujourdhui = datetime.now()
        
        with open(self.log_file, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            
            relances = self.compter_relances(prospect.get("email", ""))
            
            if action in ["relance_j3", "relance_j7", "relance_j14"]:
                relances += 1
            
            prochaine_relance = self.calculer_prochaine_relance(statut, relances)
            
            writer.writerow([
                prospect.get("id", ""),
                prospect.get("nom_entreprise", ""),
                prospect.get("email", ""),
                action,
                aujourdhui.strftime("%Y-%m-%d %H:%M"),
                statut,
                relances,
                prochaine_relance.strftime("%Y-%m-%d") if prochaine_relance else "",
                ""
            ])
    
    def compter_relances(self, email):
        count = 0
        if self.log_file.exists():
            with open(self.log_file, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row.get("email") == email and "relance" in row.get("derniere_action", ""):
                        count += 1
        return count
    
    def get_prospects_a_relancer(self):
        """Retourne les prospects à relancer"""
        aujourdhui = datetime.now().date()
        a_relancer = []
        
        if self.log_file.exists():
            with open(self.log_file, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row.get("prochain_relance"):
                        date_relance = datetime.strptime(row["prochain_relance"], "%Y-%m-%d").date()
                        if date_relance <= aujourdhui:
                            a_relancer.append(row)
        
        return a_relancer
    
    def generer_rapport(self):
        """Génère un rapport de suivi"""
        stats = {
            "total_prospects": 0,
            "a_relancer": 0,
            "en_negociation": 0,
            "signes": 0,
            "archives": 0
        }
        
        if self.log_file.exists():
            with open(self.log_file, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    stats["total_prospects"] += 1
                    statut = row.get("statut", "")
                    if statut == "en_attente":
                        stats["a_relancer"] += 1
                    elif statut == "negociation":
                        stats["en_negociation"] += 1
                    elif statut == "signe":
                        stats["signes"] += 1
                    elif statut == "archive":
                        stats["archives"] += 1
        
        return stats


if __name__ == "__main__":
    agent = AgentSuivi()
    
    print("=== AGENT DE SUIVI COMMERCIAL ===")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print()
    
    stats = agent.generer_rapport()
    print(f"Prospects en suivi: {stats['total_prospects']}")
    print(f"À relancer: {stats['a_relancer']}")
    print(f"En négociation: {stats['en_negociation']}")
    print(f"Signés: {stats['signes']}")
    print()
    
    a_relancer = agent.get_prospects_a_relancer()
    if a_relancer:
        print(f"⚠️ {len(a_relancer)} prospects à relancer:")
        for p in a_relancer:
            print(f"  - {p['nom_entreprise']} ({p['email']})")
    else:
        print("✓ Aucun prospect à relancer")