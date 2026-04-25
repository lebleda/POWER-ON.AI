#!/usr/bin/env python3
"""
Generation de links de paiement - POWER ON.AI
Accepte paiements via Mobile Money, PayPal, Stripe, Western Union
"""

import csv
from datetime import datetime, timedelta
from pathlib import Path
from automation.agent_suivi_leads import load_leads, save_leads

PAYMENTS_FILE = "data/paiements.csv"

def creer_lien_paiement(lead_id, montant, methode=None):
    """Cree un lien de paiement pour un lead"""
    leads = load_leads()
    lead = None
    for l in leads:
        if l['id'] == str(lead_id):
            lead = l
            break
    
    if not lead:
        return {"error": "Lead non trouvé"}
    
    entreprise = lead['entreprise']
    email = lead['email']
    
    # Generer les options de paiement
    paiement = {
        'id': f"PAY-{lead_id}-{datetime.now().strftime('%Y%m%d%H%M')}",
        'date': datetime.now().strftime('%Y-%m-%d'),
        'lead_id': lead_id,
        'entreprise': entreprise,
        'email': email,
        'montant': montant,
        'statut': 'en_attente',
        'lien_paypal': f"https://paypal.me/poweronai/{montant}",
        'lien_stripe': f"https://buy.stripe.com/test_{lead_id}",  # Remplacer avec vrai lien
    }
    
    # Mobile Money Togo (Moov)
    paiement['mobile_money'] = f"Moov: +228 90 00 00 00 - Envoyez {montant * 650} CFA"
    
    # Sauvegarder
    sauvegarder_paiement(paiement)
    
    return paiement

def sauvegarder_paiement(paiement):
    """Sauvegarde le paiement dans le CSV"""
    file = Path(PAYMENTS_FILE)
    nouveau = not file.exists()
    
    with open(file, 'a', encoding='utf-8', newline='') as f:
        if nouveau:
            fieldnames = ['id', 'date', 'lead_id', 'entreprise', 'email', 'montant', 'statut', 'lien_paypal', 'lien_stripe', 'date_paye']
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
        else:
            writer = csv.DictWriter(f, fieldnames=paiement.keys())
        writer.writerow(paiement)

def generer_facture(lead_id, services, prix):
    """Genere une facture"""
    leads = load_leads()
    lead = None
    for l in leads:
        if l['id'] == str(lead_id):
            lead = l
            break
    
    if not lead:
        return None
    
    entreprise = lead['entreprise']
    contact = lead.get('contact', '')
    
    total = sum(prix)
    
    facture = f"""
===============================================
FACTURE N°{datetime.now().strftime('%Y%m%d')}-{lead_id}
===============================================

Date: {datetime.now().strftime('%d/%m/%Y')}
Echeance: {(datetime.now() + timedelta(days=7)).strftime('%d/%m/%Y')}

Client: {contact}
Entreprise: {entreprise}
Email: {lead['email']}

---------------------------------------------
PRESTATION(S):
"""
    
    for service, prix_service in zip(services, prix):
        facture += f"  {service} .......... {prix_service} $\n"
    
    fca = total * 650
    facture += f"""---------------------------------------------
SOUS-TOTAL: {total} $
TVA (0%): 0 $
TOTAL: {total} $
===============================================

MODES DE PAIEMENT ACCEPTES:

1. MOBILE MONEY (Recommande)
   Operateur: Moov Togo / TMoney
   Numero: +228 90 00 00 00
   Envoyer: {fca} CFA (1$ = 650 CFA)
   
2. PAYPAL
   Email: contact@poweronai02@gmail.com
   Lien: https://paypal.me/poweronai/{total}
   
3. WESTERN UNION
   Nom: [TON NOM COMPLET]
   Pays: Togo
   
4. VIREMENT BANKAIRE
   IBAN: [TON IBAN]
   BIC: [TON BIC]

==============================================
CONDITIONS:
- Acompte 50% pour demarrer
- Solde a la livraison
- Site livre sous 48h apres paiement

WhatsApp: +228 90 00 00 00
Email: contact@poweronai02@gmail.com
==============================================
"""
    
    return facture

def envoyer_facture(lead_id, services, prix):
    """Genere et affiche la facture"""
    facture = generer_facture(lead_id, services, prix)
    if facture:
        print(facture)
        return True
    return False

def voir_paiements():
    """Affiche tous les paiements"""
    file = Path(PAYMENTS_FILE)
    if not file.exists():
        print("Aucun paiement enregistre")
        return
    
    print("\n" + "="*60)
    print("HISTORIQUE PAIEMENTS")
    print("="*60)
    
    with open(file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"\n{row['id']} - {row['entreprise']}")
            print(f"  Montant: {row['montant']} $")
            print(f"  Statut: {row['statut']}")
            print(f"  Date: {row['date']}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        
        if cmd == "--creer" and len(sys.argv) > 3:
            # python paiement.py --creer 1 75
            lead_id = sys.argv[2]
            montant = sys.argv[3]
            result = creer_lien_paiement(lead_id, montant)
            if result.get('error'):
                print(result['error'])
            else:
                print(f"Lien cree: {result['id']}")
                print(f"PayPal: {result['lien_paypal']}")
        
        elif cmd == "--facture" and len(sys.argv) > 3:
            # python paiement.py --facture 1 Site web vitrine 75
            lead_id = sys.argv[2]
            # Last arg is prix, rest is service
            prix = [int(sys.argv[-1])]
            services = [" ".join(sys.argv[3:-1])] if len(sys.argv) > 4 else [sys.argv[3]]
            envoyer_facture(lead_id, services, prix)
        
        elif cmd == "--liste":
            voir_paiements()
        
        else:
            print("Commandes:")
            print("  python paiement.py --creer 1 75")
            print("  python paiement.py --facture 1 Site 75")
            print("  python paiement.py --liste")
    else:
        print("Commandes:")
        print("  python paiement.py --creer 1 75")
        print("  python paiement.py --facture 1 Site 75")
        print("  python paiement.py --liste")