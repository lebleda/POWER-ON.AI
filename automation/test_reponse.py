"""
Script de test - Simule une reponse par email
Pour tester le flow complet de l'agent commercial
"""

import csv
import datetime

def simuler_reponse_email():
    """Simule une reponse d'un prospect interesse"""
    
    # Lire le prospect depuis prospects.csv
    prospects = []
    with open('data/prospects.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get('Statut', '').strip() == 'nouveau':
                prospects.append(row)
    
    if not prospects:
        print("[TEST] Aucun prospect nouveau trouve")
        return
    
    prospect = prospects[0]
    email = prospect.get('Email', '')
    entreprise = prospect.get('Entreprise', '')
    
    print(f"[TEST] Simulation reponse de: {email} ({entreprise})")
    
    if 'restaurant' in entreprise.lower():
        services = 'restaurant, bar, livraison'
    elif 'boutique' in entreprise.lower():
        services = 'boutique, vetements'
    else:
        services = 'services divers'
    
    # Ajouter dans prospects-interesses avec statut interesse
    with open('data/prospects-interesses.csv', 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.datetime.now().strftime('%Y-%m-%d'),
            entreprise,
            email,
            prospect.get('Telephone', ''),
            prospect.get('Adresse', ''),
            services,
            'interesse',
            ''
        ])
    
    # Mettre a jour le statut dans prospects.csv
    lignes = []
    with open('data/prospects.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get('Email', '') == email and row.get('Entreprise', '') == entreprise:
                row['Statut'] = 'interesse'
            lignes.append(row)
    
    with open('data/prospects.csv', 'w', newline='', encoding='utf-8') as f:
        fieldnames = list(lignes[0].keys())
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(lignes)
    
    print(f"[TEST] OK: {entreprise} est maintenant interesse")
    print(f"[TEST] L'agent creation va maintenant creer le site...")


if __name__ == "__main__":
    simuler_reponse_email()