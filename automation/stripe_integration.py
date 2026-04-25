"""
Stripe Integration - POWER ON.AI
Gestion des paiements et abonnements
"""
import datetime
import logging
import sys
from pathlib import Path

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

import stripe
from dotenv import load_dotenv

ENV_FILE = Path(__file__).parent.parent / ".env"
if ENV_FILE.exists():
    load_dotenv(ENV_FILE)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

stripe.api_key = None


def init_stripe():
    """Initialise Stripe avec la clé API"""
    global stripe
    
    import os
    stripe_key = os.getenv("STRIPE_SECRET_KEY", "sk_test_votre_cle")
    
    if stripe_key and stripe_key != "sk_test_votre_cle":
        stripe.api_key = stripe_key
        logger.info("Stripe initialisé avec succès")
        return True
    else:
        logger.warning("STRIPE_SECRET_KEY non configurée dans .env")
        return False


def get_abonnements():
    """Récupère les abonnements actifs"""
    if not stripe.api_key:
        return []
    
    try:
        abos = stripe.Subscription.list(limit=100, status="active")
        return [
            {
                "id": sub.id,
                "client": sub.customer,
                "plan": sub.items.data[0].price.id if sub.items.data else None,
                "status": sub.status,
                "current_period_end": datetime.datetime.fromtimestamp(sub.current_period_end),
                "amount": sub.items.data[0].price.unit_amount / 100 if sub.items.data else 0
            }
            for sub in abos.data
        ]
    except stripe.error.AuthenticationError:
        logger.error("Clé API Stripe invalide")
        return []
    except Exception as e:
        logger.error(f"Erreur获取abonnements: {e}")
        return []


def get_paiements_recents(nbre=10):
    """Récupère les paiements récents"""
    if not stripe.api_key:
        return []
    
    try:
        paiements = stripe.PaymentIntent.list(limit=nbre)
        return [
            {
                "id": p.id,
                "montant": p.amount / 100,
                "statut": p.status,
                "date": datetime.datetime.fromtimestamp(p.created),
                "client": p.customer
            }
            for p in paiements.data
        ]
    except Exception as e:
        logger.error(f"Erreur获取paiements: {e}")
        return []


def creer_session_paiement(amount_cents: int, email: str, description: str):
    """Crée une session de paiement Stripe Checkout"""
    if not stripe.api_key:
        return None
    
    try:
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[{
                "price_data": {
                    "currency": "eur",
                    "product_data": {"name": description},
                    "unit_amount": amount_cents,
                },
                "quantity": 1,
            }],
            mode="payment",
            customer_email=email,
            success_url="https://votre-site.com/success",
            cancel_url="https://votre-site.com/cancel",
        )
        return session.url
    except Exception as e:
        logger.error(f"Erreur création paiement: {e}")
        return None


def creer_abonnement(email: str, price_id: str):
    """Crée un abonnement Stripe"""
    if not stripe.api_key:
        return None
    
    try:
        customer = stripe.Customer.create(email=email)
        
        sub = stripe.Subscription.create(
            customer=customer.id,
            items=[{"price": price_id}],
            payment_behavior="default_incomplete",
            expand=["latest_invoice.payment_intent"],
        )
        return sub
    except Exception as e:
        logger.error(f"Erreur création abonnement: {e}")
        return None


def verifier_paiement(client_id: str):
    """Vérifie le statut du paiement d'un client"""
    if not stripe.api_key:
        return {"status": "non Configure"}
    
    try:
        invoices = stripe.Invoice.list(customer=client_id, limit=5)
        
        for inv in invoices.data:
            if inv.status == "paid":
                return {
                    "status": "OK",
                    "dernier_paiement": datetime.datetime.fromtimestamp(inv.status_transitions.paid_at),
                    "montant": inv.amount_paid / 100
                }
            elif inv.status == "open":
                return {
                    "status": "en_attente",
                    "montant": inv.amount_due / 100
                }
        
        return {"status": "Aucun paiement"}
    except Exception as e:
        logger.error(f"Erreur vérification: {e}")
        return {"status": "erreur", "msg": str(e)}


def get_balance():
    """Récupère le balance Stripe"""
    if not stripe.api_key:
        return {"available": 0, "pending": 0}
    
    try:
        balance = stripe.Balance.retrieve()
        return {
            "available": balance.available[0].amount / 100 if balance.available else 0,
            "pending": balance.pending[0].amount / 100 if balance.pending else 0
        }
    except Exception as e:
        logger.error(f"Erreur获取balance: {e}")
        return {"available": 0, "pending": 0}


def generer_rapport_financier():
    """Génère le rapport financier Stripe"""
    if not stripe.api_key:
        return "Stripe non configuré"
    
    balance = get_balance()
    abos = get_abonnements()
    paiements = get_paiements_recents()
    
    rapport = f"""
╔══════════════════════════════════════╗
║   RAPPORT FINANCIER - POWER ON.AI     ║
╚══════════════════════════════════════╝

💰 SOLDE:
• Disponible: {balance['available']:.2f}€
• En attente: {balance['pending']:.2f}€

📊 ABONNEMENTS:
• Actifs: {len(abos)}

💳 DERNIERS PAIEMENTS:
"""
    for p in paiements[:5]:
        rapport += f"• {p['montant']:.2f}€ - {p['statut']} - {p['date'].strftime('%Y-%m-%d')}\n"
    
    return rapport


if __name__ == "__main__":
    init_stripe()
    
    if stripe.api_key:
        logger.info(generer_rapport_financier())
    else:
        logger.info("Configurer STRIPE_SECRET_KEY dans .env")