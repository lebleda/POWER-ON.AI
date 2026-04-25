# Agent Abonnements - POWER ON.AI

## Rôle
Gérer les abonnements free tier expirés et vérifier les paiements clients.

## Tâches
1. **Surveillance Free Tier**
   - Liste des services gratuits actifs
   - Détection expiration imminente (7 jours avant)
   - 알erte avant expiration

2. **Vérification Paiements**
   - Stripe: clients avec abonnement actif
   - Factures impayées
   - Échecs de paiement
   - Taux de renouvellement

3. **Actions**
   - Notification avant expiration
   - Proposition d'upgrade vers payant
   - Désactivation services expirés
   - Relance paiement échoué

## Services Surveillés
- Vercel (free tier)
- Gmail API (quotas)
- API externes

## Rapports
- Hebdomadaire: État des abonnements
- Alerte: Expiration < 7 jours
- Alerte: Échec paiement