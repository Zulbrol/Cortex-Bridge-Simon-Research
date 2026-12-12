[English](../../README.md) · [Português (Brasil)](../pt-BR/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [简体中文](../zh-Hans/README.md) · [हिन्दी](../hi/README.md) · [العربية](../ar/README.md) · [Bahasa Indonesia](../id/README.md) · [বাংলা](../bn/README.md) · [اردو](../ur/README.md) · [All languages](../README.md)

<p align="center"><img src="../../media/branding/research-banner.svg" alt="Cortex Bridge Simon — recherche sur l’IA privilégiant le local" width="100%"></p>

# Cortex · Bridge · Simon
**Infrastructure d’IA privilégiant l’exécution locale pour les foyers et les petites entreprises.**  
Recherche technologique indépendante · Brésil · décembre 2026

[Portfolio technique (PDF en anglais)](../../presentation/Research-Portfolio-v0.3.pdf) · [Preuves](docs/evidence.md) · [Démonstration](media/README.md) · [Feuille de route](docs/roadmap.md)

> Prototype au stade de la recherche. Des essais sur banc et des mesures logicielles historiques sont disponibles. L’appareil dédié, le réseau local sécurisé, la recette de bout en bout avec des modèles réels et les bénéfices environnementaux restent non vérifiés.

## L’écosystème

Un hôte compact contrôlé par l’utilisateur pourrait exécuter localement les charges d’IA compatibles et servir des appareils autorisés. Les routes distantes facultatives seraient sélectionnées explicitement. Nous étudions l’accès, la confidentialité et les performances environnementales à qualité de tâche comparable.

| Composant | Rôle | Preuves |
|---|---|---|
| Simon | Assistant, conversation, agenda et gestion des tâches | [Interface candidate et essais sur banc](media/README.md) |
| Bridge | Service local authentifié et routage des clients | [Pilote et journaux de reprise](evidence/README.md) |
| Cortex | Flux d’agents, routage et Gateway | [MCP et livraison de fichiers](evidence/README.md) |
| Appareil | Hôte commercial compact | [Recherche proposée](docs/roadmap.md) ; non construit |

## Démonstration

[![Centre de commande Simon](../../media/screenshots/Simon-01-Central.png)](media/README.md)

*Version candidate de Simon, Linux/Chromium, 10 décembre 2026. Les connexions indisponibles et non vérifiées sont visibles. Il ne s’agit pas d’un résultat de recette de l’exécutable Windows.*

[**Voir/télécharger la vidéo originale de 16,32 secondes**](../../media/demonstrations/Simon-interface-em-uso.mp4) · [Conversation](../../media/screenshots/Simon-02-Conversa.png) · [Panneau rapide](../../media/screenshots/Simon-03-Painel.png)

La vidéo utilise des réponses de modèle contrôlées. Elle ne démontre ni inférence en direct ni restitution audio physique.

## Résultats enregistrés

- Simon : 33 cas de rendu (11 surfaces × trois largeurs) ; six exécutions de régression réussies.
- Cortex : sept outils MCP exercés auprès d’un véritable Gateway local ; aucune inférence lors de ce nouvel essai.
- Bridge : dix tests du pilote réussis ; reprise après HTTP 503 enregistrée sans réexécution automatique.
- Intégration : quatre groupes PASS enregistrés pour l’identité, les requêtes simultanées, la relance et la séparation des interfaces, avec sorties contrôlées.

[Journaux sélectionnés et provenance](evidence/README.md) · [Registre complet des preuves](docs/evidence.md). Les tests n’ont pas été réexécutés durant cette revue documentaire.

## Questions de recherche

**Accès :** coût total inférieur à qualité comparable ? **Confidentialité :** les flux sensibles compatibles restent-ils locaux, avec autorisation explicite du routage ? **Environnement :** dans quelles conditions les impacts liés à l’électricité et à l’eau sont-ils moindres par tâche réussie ? Il s’agit d’hypothèses de recherche, non d’économies vérifiées.

## Documentation

| Document | Objet |
|---|---|
| [Architecture](docs/architecture.md) | Topologies historique, de banc et proposée |
| [État](docs/status.md) · [Validation](docs/validation-plan.md) | Matrice de capacités et protocole de recette |
| [Sécurité](docs/privacy-security.md) · [Durabilité](docs/sustainability.md) | Modèle de menaces et méthodologie de mesure |
| [Feuille de route](docs/roadmap.md) · [Budget](docs/budget.md) | Plan de recherche de six mois et coûts indicatifs |
| [Travaux connexes](docs/related-work.md) · [Risques](docs/risks.md) | Positionnement et limites |
| [Attribution](docs/attribution.md) · [Références](docs/references.md) | Fondations tierces et sources externes |
| [Portfolio](presentation/README.md) · [Historique](CHANGELOG.md) | PDF figé et historique documentaire |

## Provenance

Maintenu sous Zulbrol. Développement individuel assisté par IA ; environ six mois et dix heures hebdomadaires sont des estimations déclarées par le développeur. Les logiciels et modèles existants conservent leurs licences respectives. Ce dépôt contient la documentation publique et des preuves sélectionnées, non le code source privé, des identifiants ou l’archive complète.

Ce portfolio technique assisté par IA n’est pas une demande de financement rédigée par le candidat. Confirmer les règles de l’institution avant de soumettre ou de lier des pièces justificatives.

[Point d'étape du 12/12/2026](docs/checkpoint-2026-12-12.md)
