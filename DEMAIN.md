# DEMAIN - Actions Priitaires
##POWER ON.AI - 25 Avril 2026

---

## MATTIN (8h-10h)

### 1. Appeler La Boule (Katib)
- Objectif: Obtenir paiement ou feedback
- Script: "Bonjour, je voulais avoir votre feedback sur le site. Des modificationsDesired? Pour le paiement on peut discuter."
- Suite: Si pas de réponse → WhatsApp

### 2. Contacter Le Palmier
- Objectif: Qualifier le besoin
- Script: "Bonjour, vous avez eu le temps de réfléchir? Quel genre de site vous souhaitez?"
- Action: Mettre à jour le tracker après l'appel

---

## MIDI (10h-14h)

### 3. Relancer Salon Coiffure 2
- Objectif: Demander paiement
- Site déjà livré: https://saloncoiffure2.vercel.app
- Message: " Voici le lien definitif. Pour le paiement de $150..."

### 4. Preparer10 emails prospection
- Collecter 10 restaurants реальных Lomé depuis Google Maps
- Extraire: Nom, Email, Telephone, Adresse

---

## APRES-MIDI (14h-18h)

### 5. Envoyer 10 emails
- Utiliser template prospection-afrique.txt
- Personnaliser chaque email

### 6. Configurer WhatsApp Business
- Creer compte si pas fait
- preparer message automatique

### 7. Mettre a jour le tracker
- Executer: python automation/agent_suivi_leads.py --stats

---

## KPIS DEMAIN
| Objectif | Realise |
|---------|--------|
| 3 appels passes | __/3 |
| 10 emails envoyes | __/10 |
| 1 paiement recu | __/1 |
| Leads aggiornes | __/3 |

---

## COMMANDE RAPIDE
```bash
# Voir stats
python -m automation.agent_suivi_leads --stats

# Voir actions du jour
python -m automation.agent_suivi_leads --actions

# Ajouter un lead
python -m automation.agent_suivi_leads --add "Nom" "Contact" "email@test.com" "+22890000000" "Lomé" "Restaurant" "Google Maps"

# Mettre a jour stade
python -m automation.agent_suivi_leads --update 1 payant
```