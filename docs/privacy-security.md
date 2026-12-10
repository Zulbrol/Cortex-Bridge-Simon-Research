# Privacy and security

Threats include untrusted LAN devices, compromised providers, malicious documents, unintended routing, stolen credentials, request replay and host compromise. NIST zero-trust guidance [4](references.md) does not grant trust solely based on network location.

| Area | Proposed controls and validation |
|---|---|
| Identity | Authenticated clients, least privilege, revocable credentials and isolation |
| Transport | Authenticated encryption for LAN; management endpoints remain private |
| Routing | Local-only fail-closed policy; explicit remote data destination and consent |
| Tools | Workspace boundaries and separate privileges; confirmation for sensitive operations |
| Storage | Retention/deletion controls, protected secrets and backups |
| Memory | Explicit opt-in; no unselected memory or hidden conversation capture |
| Recovery | Bounded timeouts, explicit retry, no automatic replay of uncertain side effects |
| Audit | Route and outcome records without personal payloads or secrets |

Recorded bench checks are not a security certification or penetration test. Historical Cortex shell is not an OS sandbox. Final LAN design remains proposed. Do not publish exploitable details, credentials or personal records in public issues.
