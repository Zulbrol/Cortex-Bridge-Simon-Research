# Architecture and data boundaries

## Historical baseline

```mermaid
flowchart LR
    S[Historical Simon] -. Local text fallback .-> G[Cortex Gateway]
    S -. Remote voice .-> R[Cloud provider]
    C[Cortex desktop] --> G
    B[Bridge loopback pilot] --> G
    G --> L[Local runtime]
    G -. Configured route .-> R
```

This is the earlier documented design, not evidence of the latest integrated release.

## December bench

```mermaid
flowchart LR
    S[Simon candidate / Chromium] --> B[Bridge listener]
    B --> G[Local Gateway]
    C[Cortex test client] --> G
    M[MCP tools] --> G
    G --> T[Controlled inference fixture]
    S -. Separate bench .-> P[Piper PCM / test sink]
```

Recorded client isolation, recovery and tool tests are on bench candidates, not necessarily the same revision. MCP retest involved no inference. Local speech synthesis was tested separately. See [evidence](evidence.md).

## Proposed appliance

```mermaid
flowchart LR
    D[Authorized LAN clients] --> A[Authenticated access]
    subgraph Host[Proposed compact host]
    A --> S[Simon]
    S --> B[Bridge]
    B --> C[Cortex and Gateway]
    C --> L[Local inference]
    C --> M[Local storage]
    end
    C -. Explicitly approved remote requests .-> R[Optional cloud services]
```

The device does not need to replace the router. OS, hardware and access protocol remain to be selected. Keep management endpoints private; a local network is not a trusted boundary.

| Data | Intended policy | Validation |
|---|---|---|
| Prompts and attachments | Local when selected; no silent remote fallback | Controlled bench, real-model egress test pending |
| Memory | Explicit selection, local persistence, deletion | 05D bench; Obsidian pending |
| Credentials | Protected local store; never in logs | Synthetic tokens; final review pending |
| Task results | Session isolation and explicit retry | Bench pass, native integration pending |
| External calls | Explicit destination and cost authorization | Provider integration pending |

See [security](privacy-security.md) and [validation](validation-plan.md).

## December 12 — reported installed local topology

The [handoff checkpoint](checkpoint-2026-12-12.md) describes Simon and Cortex sharing one local Bridge process and one Qwen inference slot; Cortex also has a separate three-operation read-only stdio MCP connection via native Goose. The reported profile disables external routes and distinguishes credentials, verification and explicit activation. Queue metadata is identity-scoped; memory graph and observed route map are different surfaces. This is a reported topology, not a verified egress audit or final appliance design. See CP12-02–06 for limits.
