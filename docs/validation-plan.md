# Prototype validation plan

## Objective

Build and evaluate a local-first AI appliance on commercially available hardware for residential and small-business environments. This is a proposed research phase, not completed work or an assurance of funding.

## Experimental stages

1. Establish a repeatable baseline on the existing development PC; verify current component versions, local-only routing, error handling and real user-facing tasks.
2. Subject to resources and compatibility checks, select a compact host with suitable memory, model runtime support and energy characteristics. Validate installation and secure access from authorized LAN devices.
3. Compare a fixed set of tasks across local and explicitly selected cloud modes at comparable task quality. Record unsuccessful tasks and unavailable features.
4. Document the prototype, results, limitations and practical setup requirements. No mass production is part of the initial validation.

## Metrics and acceptance evidence

| Dimension | Measurement approach |
| --- | --- |
| Functional quality | Fixed task suite, success criteria, human review where necessary; report pass/fail/skip |
| Latency and throughput | Cold/warm start; median and tail latency; tokens per second where observable |
| Electricity | Wall-meter idle and active power; watt-hours per completed task; include idle time for always-on use |
| Water and emissions | Transparent estimates with regional electricity and provider-specific information when available; report uncertainty and direct versus indirect water impacts separately |
| Privacy | Synthetic sensitive test inputs; verify no unauthorized outbound requests during supported local-only workflows |
| Security | Authentication, access control, isolation, restart and failure handling, and authorized negative tests in a controlled environment |
| Affordability | Hardware amortization, electricity, maintenance, model/API fees and task success; compare equivalent use cases |

Cloud providers may not expose comparable per-task energy or water data. Where data are unavailable, report that limitation rather than inventing precise savings. Local processing is not inherently cheaper, safer or greener in every scenario.

## Resource needs

Potential needs include a compact research host, network equipment, energy measurement, storage, and a limited external API budget for controlled comparisons. Actual procurement depends on funding, hardware compatibility and quotations. No hardware has been represented as acquired through this research proposal.
