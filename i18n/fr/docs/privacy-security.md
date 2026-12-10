[English / original](../../../docs/privacy-security.md) · [Français](../README.md) · [Langues](../../README.md)

# Confidentialité et sécurité

Les menaces incluent des appareils LAN non fiables, fournisseurs compromis, documents malveillants, routage involontaire, identifiants volés, rejeu de requêtes et compromission de l’hôte. Les directives zero trust du NIST [4](references.md) n’accordent pas de confiance sur la seule base de la localisation réseau.

| Domaine | Contrôles et validation proposés |
|---|---|
| Identité | Clients authentifiés, moindre privilège, identifiants révocables et isolation |
| Transport | Chiffrement authentifié pour LAN ; endpoints de gestion privés |
| Routage | Politique locale bloquant en cas de défaillance ; destination distante et consentement explicites |
| Outils | Périmètres de workspace et privilèges distincts ; confirmation des opérations sensibles |
| Stockage | Contrôles de rétention/suppression, secrets et sauvegardes protégés |
| Mémoire | Opt-in explicite ; pas de mémoire non sélectionnée ni capture cachée de conversation |
| Reprise | Délais d’expiration bornés, relance explicite, pas de rejeu automatique d’effets incertains |
| Audit | Registres de route et de résultat sans contenu personnel ni secrets |

Les vérifications sur banc ne constituent ni certification de sécurité ni test d’intrusion. Le shell historique de Cortex n’est pas un sandbox OS. La conception LAN finale demeure proposée. Ne pas publier de détails exploitables, identifiants ou données personnelles dans des issues publiques.
