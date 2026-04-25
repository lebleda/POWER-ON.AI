#!/usr/bin/env python3
"""
Stripe Payment Integration - POWER ON.AI
Systeme de paiement professionnel avec Stripe Checkout
"""

import os
import sys
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

ENV_FILE = Path(__file__).parent.parent / ".env"
if ENV_FILE.exists():
    load_dotenv(ENV_FILE)

STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY", "")
STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET", "")

def init_stripe():
    """Initialise Stripe"""
    global stripe
    try:
        import stripe as stripe_lib
        stripe = stripe_lib
        if STRIPE_SECRET_KEY and STRIPE_SECRET_KEY != "sk_test_votre_cle_stripe":
            stripe.api_key = STRIPE_SECRET_KEY
            print("Stripe initialise")
            return True
        else:
            print("ERREUR: Configurer STRIPE_SECRET_KEY dans .env")
            return False
    except ImportError:
        print("Installer stripe: pip install stripe")
        return False

def creer_session_paiement(email, montant, description, entreprise):
    """Cree une session de paiement Stripe"""
    if not STRIPE_SECRET_KEY or STRIPE_SECRET_KEY == "sk_test_votre_cle_stripe":
        return None
    
    try:
        taux_cfa = 650
        montant_cfa = int(montant * taux_cfa)
        
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[{
                "price_data": {
                    "currency": "eur",
                    "product_data": {
                        "name": description,
                        "description": f"POWER ON.AI - {entreprise}"
                    },
                    "unit_amount": int(montant * 100),
                },
                "quantity": 1,
            }],
            mode="payment",
            customer_email=email,
            success_url="https://poweronai.com/success?payment=ok",
            cancel_url="https://poweronai.com/cancel?payment=cancel",
            metadata={
                "entreprise": entreprise,
                "service": description
            }
        )
        return session
    except Exception as e:
        print(f"Erreur Stripe: {e}")
        return None

def generer_lien_paiement(lead_id, email, montant, service, entreprise):
    """Genere un lien de paiement Stripe"""
    session = creer_session_paiement(email, montant, service, entreprise)
    
    if session:
        return {
            "id": session.id,
            "url": session.url,
            "montant": montant,
            "email": email,
            "description": service,
            "entreprise": entreprise
        }
    else:
        return None

def generer_checkout_link(email, montant, produit, entreprise):
    """Genere un lien checkout sans API (methode simple)"""
    taux_cfa = 650
    montant_eur = montant
    
    lien = f"https://buy.stripe.com/test?email={email}&amount={int(montant_eur*100)}&product={produit.replace(' ', '%20')}"
    
    return {
        "url": lien,
        "montant": montant_eur,
        "email": email,
        "produit": produit
    }

def creer_page_paiement(email, produit, prix):
    """Cree une page de paiement via Stripe (sans code backend)"""
    return {
        "stripe_checkout": f"https://checkout.stripe.com/pay/{produit.replace(' ','-')}",
        "email": email,
        "produit": produit,
        "prix": prix
    }

if __name__ == "__main__":
    if init_stripe():
        # Test
        result = creer_session_paiement("test@email.com", 75, "Site web vitrine", "Restaurant Test")
        if result:
            print(f"Session creee: {result.url}")
        else:
            print("Erreur creation session")
    else:
        print("Stripe non configure")
        print("\nPour configurer:")
        print("1. Aller sur https://dashboard.stripe.com/test/apikeys")
        print("2. Copier la cle secrete (sk_test_...)")
        print("3. La mettre dans .env: STRIPE_SECRET_KEY=sk_test_...")