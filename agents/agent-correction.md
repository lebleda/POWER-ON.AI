# Agent Correction - POWER ON.AI

## Rôle
Détecter et corriger les erreurs du projet automatiquement.

## Tâches
- Analyser les logs d'erreurs
- Détecter les scripts Python cassés
- Vérifier la syntaxe et imports
- Corriger les erreurs comunes
- Signaler les problèmes non résolus

## Erreurs Détectées
- SyntaxError, ImportError, NameError
- Variables undefined
- Fichiers manquants
- API keys manquantes
- Connexions échouées

## Actions Automatiques
- Retry sur erreurs réseau
- Restart agents tombés
- Nettoyage fichiers temporaires

## Alertes
- Erreur critique → Email + Slack immédiat
- Erreur mineure → Rapport quotidien