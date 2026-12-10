# Architecture and data boundaries

## Documented development baseline

The diagram represents the architecture described by the existing project documentation, not a verified full-stack installation. The earlier Bridge pilot is restricted to the host machine. Simon's earlier documented version uses cloud voice services and can use a local Cortex text fallback. Full integration must be revalidated on the latest build.

```mermaid
flowchart LR
    U[User] --> S[Simon assistant]
    U --> C[Cortex desktop workflows]
    S -. Historical local text fallback .-> G[Local Cortex gateway]
    S -. Historical remote voice path .-> R[External AI services]
    B[Bridge pilot] --> G
    C --> G
    G --> L[Local model runtime]
    G -. Configured remote route .-> R
```

The documented Cortex gateway provides configurable routing, local inference, workflow context and checkpoints. The Bridge pilot adds a local authenticated API for clients and a dedicated local inference route. The historical Simon interface offers voice, text and task interactions. These features are described in separate development repositories; documentation alone does not prove that their newest builds operate together.

## Proposed appliance

```mermaid
flowchart LR
    subgraph LAN[Home or small-business network]
      D[Authorized client devices] --> A[Authenticated local access]
      A --> B[Bridge service]
      B --> C[Cortex orchestration and gateway]
      C --> L[Local inference runtime]
      C --> M[Local data and task storage]
      A --> S[Simon assistant interface]
      S --> B
    end
    C -. Explicitly approved external requests .-> R[Optional cloud providers]
```

Concept only: a dedicated commercial mini-PC or equivalent host, rather than custom manufacturing. The actual network architecture, operating system, hardware model and access method have not been finalized. A local network is not a security boundary by itself.

## Design requirements to validate

- Deny unapproved external routing in local-only mode; fail visibly when local inference is unavailable.
- Require authenticated and authorized client access; prevent unrestricted exposure to the internet.
- Separate user permissions and sensitive storage; protect credentials and encrypted data where appropriate.
- Document which features use local processing, external APIs or both.
- Measure task quality, latency and resource use before making claims about performance.
- Preserve user control over permissions, model selection, data export and deletion.

No security certification or production deployment is claimed.
