<p align="center"><img src="media/branding/research-banner.svg" alt="Cortex Bridge Simon — local-first AI research" width="100%"></p>

[English](README.md) · [Português (Brasil)](i18n/pt-BR/README.md) · [Español](i18n/es/README.md) · [Français](i18n/fr/README.md) · [简体中文](i18n/zh-Hans/README.md) · [हिन्दी](i18n/hi/README.md) · [العربية](i18n/ar/README.md) · [Bahasa Indonesia](i18n/id/README.md) · [বাংলা](i18n/bn/README.md) · [اردو](i18n/ur/README.md) · [Translation status](i18n/README.md)

# Cortex · Bridge · Simon
**Local-first AI infrastructure for homes and small businesses.**  
Independent technology research · Brazil · December 2026

[Technical portfolio (EN / PT-BR)](presentation/README.md) · [Evidence](docs/evidence.md) · [Demo](media/README.md) · [Roadmap](docs/roadmap.md) · [Português](i18n/pt-BR/README.md)

> Research-stage prototype. Bench tests and historical software measurements are available. The dedicated appliance, secure LAN, real-model end-to-end acceptance and environmental benefits remain unverified.

**December 12 development checkpoint:** [reported Windows R05 and integrated local tests](docs/checkpoint-2026-12-12.md) · [Português](i18n/pt-BR/docs/checkpoint-2026-12-12.md). Supporting records pending; no final acceptance or new independent reproduction.

## The ecosystem

A compact user-controlled host could execute supported AI workloads locally and serve authorized devices. Optional remote routes would be explicitly selected. We investigate access, privacy and environmental performance at comparable task quality.

| Component | Role | Evidence |
|---|---|---|
| Simon | Assistant, conversation, agenda and task controls | [Candidate UI and bench checks](media/README.md) |
| Bridge | Authenticated local service and client routing | [Pilot and recovery logs](evidence/bridge/) |
| Cortex | Agent workflows, routing and Gateway | [MCP and file delivery](evidence/cortex/) |
| Appliance | Compact commercial host | [Proposed research](docs/roadmap.md); not built |

## Demonstration

[![Simon command center](media/screenshots/Simon-01-Central.png)](media/README.md)

*Simon candidate, Linux/Chromium, December 10, 2026. Unavailable and unverified connections are visible. Not a Windows executable acceptance result.*

[**Watch/download the original 16.32-second video**](media/demonstrations/Simon-interface-em-uso.mp4) · [Conversation](media/screenshots/Simon-02-Conversa.png) · [Quick panel](media/screenshots/Simon-03-Painel.png)

The recorded video uses controlled model responses. It does not establish live model inference or physical audio playback.

## Recorded results

- Simon: 33 render cases (11 surfaces × three widths); six regression executions passed.
- Cortex: seven MCP tools exercised against a real local Gateway; zero inference in that retest.
- Bridge: ten pilot tests passed; recorded recovery from HTTP 503 without replay.
- Integration: four recorded PASS groups for identity, overlapping requests, retry and UI separation with controlled outputs.

[Selected logs and provenance](evidence/README.md) · [Full evidence register](docs/evidence.md). Tests were not rerun during this documentation review.

[New follow-up: Simon R02 memory and Obsidian](evidence/simon/memory-r02/README.md). Three bench reproductions and a separate Windows operator report. Physical voice quality is not approved.

## Research questions

**Access:** lower total cost at comparable quality? **Privacy:** supported sensitive workflows remain local, with explicit routing authorization? **Environment:** under which conditions are electricity and water-associated impacts lower per successful task? These are research hypotheses, not verified savings.

## Documentation

| Document | Purpose |
|---|---|
| [Architecture](docs/architecture.md) | Historical, bench and proposed topology |
| [Status](docs/status.md) · [Validation](docs/validation-plan.md) | Capability matrix and acceptance protocol |
| [Security](docs/privacy-security.md) · [Sustainability](docs/sustainability.md) | Threat model and measurement methodology |
| [Roadmap](docs/roadmap.md) · [Budget](docs/budget.md) | Six-month research plan and indicative costs |
| [Related work](docs/related-work.md) · [Risks](docs/risks.md) | Positioning and limitations |
| [Attribution](docs/attribution.md) · [References](docs/references.md) | Upstream foundations and external sources |
| [Portfolio](presentation/README.md) · [Changelog](CHANGELOG.md) | Frozen PDF and documentation history |

## Provenance

Maintained under Zulbrol. Individual, AI-assisted development; approximately six months and ten hours per week are developer-reported estimates. Existing software and models retain their respective licenses. This repository contains public documentation and selected evidence, not private source code, credentials or the complete evidence archive.

This AI-assisted technical portfolio is not an applicant-authored funding proposal. Confirm the institution's rules before submitting or linking supporting material.
