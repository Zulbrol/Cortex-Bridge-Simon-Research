[English / original](../../../docs/evidence.md) · [Français](../README.md) · [Langues](../../README.md)

# Registre des preuves techniques

État : revue documentaire préliminaire, décembre 2026. Les chiffres ci-dessous sont des résultats historiques rapportés par la documentation technique existante du projet, non des reproductions indépendantes effectuées pour ce dépôt public. Les dépôts sources restent séparés. Les fichiers JSON bruts de benchmarks cités dans le README de Cortex ne figuraient pas dans l’arborescence accessible lors de cette revue.

| ID | Document source (interne) | Observation documentée | Périmètre / limite |
|---|---|---|---|
| C-01 | README Cortex, 18 oct. 2026 | Suite interface : 943 réussites, 18 ignorés, 6 expirations ; réexécution sérielle des fichiers concernés : 80/80 réussites | Rapport historique, non nouvel essai de la version actuelle |
| C-02 | README Cortex, 25–26 oct. 2026 | 57 tests Python réussis ; 135/135 tests Rust ciblés ; 3/3 tests MCP ; 15/15 tests UI ciblés | Contrôles historiques de composants, non sécurité de bout en bout ni certification |
| C-03 | README Cortex, 26 oct. 2026 | Batterie de programmation locale MiniCPM-o 4.5 9B : 13/19 vérifications, 2/5 tâches, 51,21 minutes, 14 appels, 1 421 tokens de sortie ; aucun appel API distant signalé | Petites tâches synthétiques sur la machine de développement ; limites importantes de précision et de latence |
| C-04 | README Cortex, référence historique Qwen 3.5 4B | 17/19 vérifications et 4/5 tâches avant divulgation des échecs ; 19/19 après retour ; 21,4 minutes signalées pour cinq tâches | Les résultats corrigés ne sont pas aveugles et ne sont pas comparables à la capacité générale de modèles cloud |
| B-01 | README Bridge, pilote local 0.1 | API locale, accès par jeton, routage local dédié via Cortex et flux local de génération d’images décrits | Pilote limité au loopback ; images conditionnelles ; aucun essai indépendant d’intégration lors de cette revue |
| S-01 | README historique et ARCHITECTURE.md de Simon | Interface vocale de bureau, gestion des tâches et repli texte local via Cortex documentés ; route vocale historique utilisant un fournisseur distant | Architecture antérieure sous l’identité JARVIS, non preuve de la dernière version |

## 10 décembre 2026 — revue du lot de preuves

L’archive privée fournie contient 120 entrées, manifeste SHA-256 compris. Les 119 entrées du manifeste correspondaient aux empreintes fournies. Le SHA-256 de l’archive correspondait également aux métadonnées du fournisseur de stockage. La vérification d’intégrité établit la cohérence des fichiers, pas la validation indépendante des conclusions des essais. Les tests ci-dessous ont été enregistrés durant le développement ; ils n’ont pas été réexécutés lors de cette revue. Des [registres publics sélectionnés et empreintes](../evidence/README.md) sont disponibles.

| ID | Fichier de preuve | Résultat enregistré | Périmètre et limites |
|---|---|---|---|
| S-02 | [Régression](../../../evidence/simon/regression.log), [UI](../../../evidence/simon/ui-check.log) | Six exécutions de régression réussies en 24,0 s ; 33 cas de rendu (11 surfaces × trois largeurs) vérifiés | Candidat Linux/Chromium et réponses de modèle contrôlées ; pas de recette native Windows |
| S-03 | [Extrait Faber](../evidence/simon/faber-excerpt.md) | Quatre tests réussis ; Piper Faber local a produit 4,1 s PCM, première écriture à 326,3 ms | Destination audio de test ; ni mesure de haut-parleur physique ni appréciation de qualité perçue |
| C-05 | [Journal MCP](../../../evidence/cortex/mcp-retest.log) | Sept outils MCP exercés auprès d’un véritable Gateway local ; reprise après absence de checkpoint | Espace de travail jetable, aucune inférence ; pas de vérification UI native |
| C-06 | [Journal texte/PNG](../../../evidence/cortex/text-png.log) | Requête texte contrôlée, intégrité PNG et relance explicite après échec | Contrat de livraison de fichier, non génération d’image par IA vérifiée |
| B-02 | [Extrait pytest](../evidence/bridge/pytest-excerpt.md), [Reprise](../../../evidence/bridge/recovery.log) | Dix tests pilote réussis ; processus Gateway arrêté/redémarré, Bridge a renvoyé 503 et repris sans réexécution | Listener local réel ; inférence contrôlée ; pas de recette finale Windows |
| I-01 | [Journal isolation](../../../evidence/integration/isolation.log) | Quatre groupes PASS : identité client, requêtes simultanées, relance explicite et séparation UI | Services locaux réels et UI navigateur ; sortie modèle contrôlée |
| S-04 | [Journal 05C](../../../evidence/simon/05c.log) | Planification, annulation, reprise et résultats durables | Banc HTTP ; aucun POST modèle |
| S-05 | [Journal 05D](../../../evidence/simon/05d.log) | Mémoire avec consentement explicite, persistance, oubli et défaillances du stockage | Banc ; Obsidian et recette native en attente |

Un journal intégré antérieur d’identité enregistre une assertion en échec. Le nouvel essai de décembre indique des réussites dans son périmètre de banc, sans établir que toutes les versions déployées sont corrigées. Le jalon historique 21/26 de Bridge ne constitue pas un décompte récent de recette. L’inférence hors ligne réelle sur la pile figée, l’audio physique, la recette native Windows, l’intégration de fournisseurs externes et le déploiement LAN sécurisé restent ouverts. La génération locale d’images et de vidéos par IA est exclue de la recette sur le matériel de développement actuel.

Les preuves fournies comprennent une vidéo d’interface candidate Simon de 16,32 secondes et des captures, désormais [publiées](../media/README.md). Les PNG de Cortex et Bridge reproduisent des journaux, non des UI natives. L’archive brute demeure privée. Un rapport Simon antérieur enregistre une assertion Agenda historique en échec ; les six régressions ultérieures ont réussi dans leur propre périmètre, sans prouver toutes les versions.

## Ce qui n’est pas encore démontré ici

- Intégration actuelle complète Cortex–Bridge–Simon sur l’ordinateur de l’utilisateur.
- Installation actuelle des exécutables Windows, déploiement Linux ou fonctionnement LAN sécurisé multiappareils.
- Économies mesurées d’énergie ou d’eau, économies de coût total ou assurance indépendante de sécurité.
- Enregistrements actuels des UI natives Cortex/Bridge et démonstrations continues de bout en bout avec modèles réels. Les captures candidates, la vidéo et les journaux de banc sélectionnés de Simon sont publiés.

## Exigences pour les futures preuves

Pour chaque essai, conserver version/commit, date, description matérielle et OS, modèle et mode de routage, entrée de tâche (données synthétiques), comportement attendu, résultat observé, temps écoulé et journaux justificatifs expurgés. Enregistrer les échecs et tests ignorés ainsi que les réussites. Éviter de publier identifiants, données personnelles, chemins privés ou détails de réseau interne.

Un résultat ne doit être qualifié de reproduction indépendante que lorsqu’une autre exécution avec la procédure enregistrée le vérifie réellement. De nouvelles preuves pourront remplacer cette référence historique.
