#!/usr/bin/env python3
"""
Agent Suivi Leads - POWER ON.AI
Surveille les leads etLance les relances automatiques
"""

import csv
from datetime import datetime, timedelta
from pathlib import Path

TRACKER_FILE = "data/leads_tracker.csv"
LOG_FILE = "data/rapport_suivi.log"

def load_leads():
    """Charge tous les leads depuis le tracker"""
    leads = []
    with open(TRACKER_FILE, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            leads.append(row)
    return leads

def save_leads(leads):
    """Sauvegarde les leads modifies"""
    if not leads:
        return
    fieldnames = list(leads[0].keys())
    with open(TRACKER_FILE, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(leads)

def get_leads_a_relancer():
    """Retourne les leads qui doivent être relancés aujourd'hui"""
    leads = load_leads()
    today = datetime.now().date()
    a_relancer = []
    
    for lead in leads:
        # Check relances
        for rel in ['date_relance_1', 'date_relance_2', 'date_relance_3']:
            if lead.get(rel) and lead[rel]:
                try:
                    date_rel = datetime.strptime(lead[rel], '%Y-%m-%d').date()
                    if date_rel <= today:
                        a_relancer.append((lead, rel))
                except ValueError:
                    pass
    return a_relancer

def get_leads_par_stade():
    """Groupe les leads par stade de conversion"""
    leads = load_leads()
    stades = {
        'nouveau': [],
        'contacte': [],
        'interesse': [],
        'devi': [],
        'negociation': [],
        'livre': [],
        'payant': []
    }
    for lead in leads:
        stade = lead.get('stade', 'nouveau')
        if stade in stades:
            stades[stade].append(lead)
    return stades

def ajouter_lead(entreprise, contact, email, telephone, whatsapp, ville, secteur, source='Automatique'):
    """Ajoute un nouveau lead"""
    leads = load_leads()
    new_id = len(leads) + 1
    new_lead = {
        'id': str(new_id),
        'date_prospect': datetime.now().strftime('%Y-%m-%d'),
        'entreprise': entreprise,
        'contact': contact or '',
        'email': email,
        'telephone': telephone or '',
        'whatsapp': whatsapp or '',
        'ville': ville,
        'secteur': secteur,
        'source': source,
        'stade': 'nouveau',
        'date_relance_1': (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d'),
        'date_relance_2': (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%d'),
        'date_relance_3': (datetime.now() + timedelta(days=14)).strftime('%Y-%m-%d'),
        'proposition': '',
        'prix': '',
        'statut_paiement': 'attente',
        'notes': ''
    }
    leads.append(new_lead)
    save_leads(leads)
    print(f"✅ Lead ajoute: {entreprise}")
    return new_lead

def mettre_a_jour_stade(lead_id, nouveau_stade):
    """Met a jour le stade d'un lead"""
    leads = load_leads()
    for lead in leads:
        if lead['id'] == str(lead_id):
            lead['stade'] = nouveau_stade
            save_leads(leads)
            print(f"Lead {lead_id} -> {nouveau_stade}")
            return True
    return False

def statistiques():
    """Affiche les stats du pipeline"""
    stades = get_leads_par_stade()
    total = sum(len(l) for l in stades.values())
    
    print("\n" + "="*50)
    print("STATISTIQUES PIPELINE - " + datetime.now().strftime('%Y-%m-%d'))
    print("="*50)
    print(f"Total leads: {total}")
    print(f"  Nouveau: {len(stades['nouveau'])}")
    print(f"  Contacte: {len(stades['contacte'])}")
    print(f"  Interessé: {len(stades['interesse'])}")
    print(f"  Devis: {len(stades['devi'])}")
    print(f"  Négociation: {len(stades['negociation'])}")
    print(f"  Livré: {len(stades['livre'])}")
    print(f"  Payant: {len(stades['payant'])}")
    
    # Taux conversion
    if total > 0:
        tx_contact = len(stades['contacte']) / total * 100
        tx_interet = len(stades['interesse']) / total * 100
        tx_livre = len(stades['livre']) / total * 100
        print(f"\nTaux contact: {tx_contact:.1f}%")
        print(f"Taux interet: {tx_interet:.1f}%")
        print(f"Taux livraison: {tx_livre:.1f}%")
    
    # Relances aujourd'hui
    a_relancer = get_leads_a_relancer()
    if a_relancer:
        print(f"\n==> {len(a_relancer)} lead(s) a relancer aujourd'hui")
        for lead, champ in a_relancer:
            print(f"  - {lead['entreprise']} ({champ})")
    print("="*50 + "\n")
    return stades

def action_rapide():
    """Affiche les actions du jour"""
    a_relancer = get_leads_a_relancer()
    stades = get_leads_par_stade()
    
    print("\n🎯 ACTIONS DU JOUR")
    print("-"*40)
    
    # Leads nouveaux sans contact
    for lead in stades['nouveau'][:3]:
        print(f"[ ] Contacter {lead['entreprise']} - {lead['email']}")
    
    # Leads a relancer
    for lead, champ in a_relancer[:3]:
        print(f"[ ] Relancer {lead['entreprise']} ({champ.replace('date_', '')})")
    
    # Prospects interesses closes
    for lead in stades['interesse'][:2]:
        print(f"[ ] Envoyer devis a {lead['entreprise']} - {lead.get('prix', '$75')}")

def log_action(action):
    """Log une action dans le rapport"""
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M')} - {action}\n")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        
        if cmd == "--stats":
            statistiques()
        elif cmd == "--actions":
            action_rapide()
        elif cmd == "--relancer":
            a_relancer = get_leads_a_relancer()
            print(f"{len(a_relancer)} leads a relancer")
        elif cmd == "--add":
            # python agent_suivi.py --add "Restaurant" "Jean" "jean@test.com" "+22890000000" "Lome" "Restaurant" "Google Maps"
            entreprise = sys.argv[2] if len(sys.argv) > 2 else "Nouveau"
            contact = sys.argv[3] if len(sys.argv) > 3 else ""
            email = sys.argv[4] if len(sys.argv) > 4 else "test@test.com"
            telephone = sys.argv[5] if len(sys.argv) > 5 else ""
            whatsapp = sys.argv[6] if len(sys.argv) > 6 else telephone
            ville = sys.argv[7] if len(sys.argv) > 7 else "Lomé"
            secteur = sys.argv[8] if len(sys.argv) > 8 else "Restaurant"
            source = sys.argv[9] if len(sys.argv) > 9 else "Automatique"
            ajouter_lead(entreprise, contact, email, telephone, whatsapp, ville, secteur, source)
        elif cmd == "--update":
            # python agent_suivi.py --update 1 livre
            if len(sys.argv) > 3:
                mettre_a_jour_stade(sys.argv[2], sys.argv[3])
        else:
            print("Commandes: --stats, --actions, --relancer, --add, --update")
    else:
        statistiques()
        action_rapide()