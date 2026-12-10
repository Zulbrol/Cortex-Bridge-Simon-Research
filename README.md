# Cortex · Bridge · Simon
**Local-first AI infrastructure for homes and small businesses**

Public technical documentation | Research prototype | December 2026

This repository documents a work-in-progress AI ecosystem that explores how useful AI assistants and agent workflows can run on personally controlled computing infrastructure. It contains documentation and an evidence register, not the application source code or a funding application.

## The ecosystem

| Component | Role | Current documented state |
| --- | --- | --- |
| Cortex | Desktop agent workflows, model routing and task orchestration | Implemented development components; historical local-model and software tests reported |
| Bridge | Local service connecting clients with inference and tools | Early authenticated, loopback-only pilot documented |
| Simon | Personal assistant interface, voice and task interactions | Development prototype; historical voice architecture includes remote services and a local text fallback |
| Dedicated appliance | Compact household or small-business AI server | Proposed; hardware, Linux compatibility and secure LAN deployment remain unvalidated |

The longer-term objective is a local-first system that can run supported tasks without sending their content to a remote model, while allowing explicitly chosen external services for other tasks. A dedicated mini-PC is a possible research platform, not a finished product.

## Research questions

- **Access and affordability:** can useful AI workflows be delivered at a lower total cost for people with limited resources?
- **Privacy and security:** can sensitive data remain local for supported workflows, with clear authorization and auditable outbound requests?
- **Environmental performance:** under what conditions does local inference use less energy or water-associated resources than cloud alternatives at comparable quality?

These are hypotheses. This repository does not claim verified environmental savings, complete offline operation, enterprise-grade security or commercial readiness.

## Documentation

- [Architecture and data boundaries](docs/architecture.md)
- [Technical evidence and limitations](docs/evidence.md)
- [Prototype validation plan](docs/validation-plan.md)
- [Media and demonstration register](media/README.md)

## Provenance and scope

Maintained under the Zulbrol GitHub account. The project integrates and adapts existing software and model ecosystems; it is not a claim to have trained the underlying models or authored all upstream software. Historical Cortex documentation identifies Goose as an application/agent foundation; historical Simon documentation credits FatihMakes' JARVIS / Mark-XXXIX-OR project. Model runtimes and models have their own upstream licenses. Review attribution and licensing before distributing binaries or source code.

This public repository deliberately excludes implementation code, credentials, private configuration and raw personal logs. No license is granted here for the separate implementation repositories. This documentation is a technical overview prepared with AI assistance; it is separate from any applicant-authored grant proposal.
