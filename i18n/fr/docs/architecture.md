[English / original](../../../docs/architecture.md) · [Français](../README.md) · [Langues](../../README.md)

# Architecture et périmètres des données

## Référence historique

```mermaid
flowchart LR
    S[Simon historique] -. Repli texte local .-> G[Cortex Gateway]
    S -. Voix distante .-> R[Fournisseur cloud]
    C[Cortex bureau] --> G
    B[Pilote Bridge loopback] --> G
    G --> L[Runtime local]
    G -. Route configurée .-> R
```

Il s’agit de la conception documentée auparavant, non d’une preuve de la dernière version intégrée.

## Banc de décembre

```mermaid
flowchart LR
    S[Simon candidat / Chromium] --> B[Listener Bridge]
    B --> G[Gateway local]
    C[Client de test Cortex] --> G
    M[Outils MCP] --> G
    G --> T[Inférence de test contrôlée]
    S -. Banc distinct .-> P[Piper PCM / destination de test]
```

Les essais enregistrés d’isolation, de reprise et d’outils concernent des candidats sur banc, pas nécessairement de même révision. Le nouvel essai MCP ne comportait aucune inférence. La synthèse vocale locale a été testée séparément. Voir les [preuves](evidence.md).

## Appareil proposé

```mermaid
flowchart LR
    D[Clients LAN autorisés] --> A[Accès authentifié]
    subgraph Host[Hôte compact proposé]
    A --> S[Simon]
    S --> B[Bridge]
    B --> C[Cortex et Gateway]
    C --> L[Inférence locale]
    C --> M[Stockage local]
    end
    C -. Requêtes distantes explicitement approuvées .-> R[Services cloud facultatifs]
```

L’appareil n’a pas besoin de remplacer le routeur. Le système d’exploitation, le matériel et le protocole d’accès restent à sélectionner. Les endpoints de gestion doivent rester privés ; un réseau local ne constitue pas en soi une frontière de confiance.

| Données | Politique visée | Validation |
|---|---|---|
| Prompts et pièces jointes | Locales si sélectionnées ; aucun repli distant silencieux | Banc contrôlé ; essai de sortie de données avec modèle réel en attente |
| Mémoire | Sélection explicite, persistance locale, suppression | Banc 05D ; Obsidian en attente |
| Identifiants | Stockage local protégé ; jamais dans les journaux | Jetons synthétiques ; revue finale en attente |
| Résultats de tâches | Isolation de session et relance explicite | Banc réussi ; intégration native en attente |
| Appels externes | Autorisation explicite de destination et de coût | Intégration fournisseurs en attente |

Voir [sécurité](privacy-security.md) et [validation](validation-plan.md).
