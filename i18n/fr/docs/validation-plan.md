[English / original](../../../docs/validation-plan.md) · [Français](../README.md) · [Langues](../../README.md)

# Protocole de validation du prototype

Objectifs proposés de recette d’ingénierie ; aucune nouvelle exécution revendiquée. Figer les versions, empreintes de paquets, OS, matériel, modèle/runtime, données de test, commandes et résultats attendus. Utiliser des profils jetables et entrées synthétiques. Conserver échecs/tests ignorés et rollback.

| ID | Expérience | Objectif initial de recette |
|---|---|---|
| A1 | Lancement/redémarrage natif | Version exacte et rollback confirmés |
| A2 | Inférence locale réelle | Au moins dix requêtes fixes ; sorties réelles ; zéro requête sortante non autorisée |
| A3 | Isolation clients et reprise | Aucun contenu intersession ni rejeu automatique de requêtes incertaines |
| A4 | Audio/HUD | Dix essais répétés micro/haut-parleur physiques ; enregistrer écrêtage, interruption, latence et échelle |
| A5 | Mémoire persistante | CRUD avec opt-in, redémarrage, isolation, pas de mémoire non sélectionnée dans payload |
| A6 | Obsidian | Coffre jetable : enregistrements/liens réels, modifications et suppression ; documenter le sens de synchronisation |
| A7 | Routes distantes | Éligibilité et autorisation de coût explicites ; pas de repli payant silencieux |
| A8 | Bridge V1 | Associer chaque exigence applicable à une preuve de version figée |

## Appareil

Choisir un hôte compatible après vérification du runtime, OS, RAM, pilotes et prix. Tester au moins deux clients LAN autorisés simultanés, transport chiffré authentifié, rejet des clients inconnus/révoqués et interruption de service. Pas d’exposition incontrôlée de l’API de gestion.

## Expériences comparatives

Utiliser au moins 20 tâches distinctes et trois répétitions par condition si possible. Comparer des critères de correction équivalents, non seulement des nombres identiques de tokens. Consigner résultats, contexte, latence, démarrage à froid/chaud, tokens, consommation au repos, Wh à la prise par tâche réussie et tentatives échouées. Suivre les coûts, amortissement et électricité compris. Ne pas inventer de données cloud d’énergie/eau indisponibles.

Chaque preuve doit comprendre date, version, environnement, procédure, résultats attendus et observés, temps écoulé, empreinte source et limites. Une reproduction indépendante nécessite une nouvelle exécution réelle.
