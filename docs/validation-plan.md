# Prototype validation protocol

Proposed engineering acceptance targets; no new execution is claimed. Freeze versions, package hashes, OS, hardware, model/runtime, test data, commands and expected outcomes. Use disposable profiles and synthetic inputs. Preserve failures/skips and rollback.

| ID | Experiment | Initial acceptance target |
|---|---|---|
| A1 | Native launch/restart | Exact version and rollback confirmed |
| A2 | Real local inference | At least ten fixed requests; actual model outputs; zero unauthorized outbound requests |
| A3 | Client isolation and recovery | No cross-session content or automatic replay of uncertain requests |
| A4 | Audio/HUD | Ten repeated physical microphone/speaker trials; record clipping, interruption, latency and scaling |
| A5 | Persistent memory | Opt-in CRUD, restart, isolation, no unselected memory in payload |
| A6 | Obsidian | Disposable vault: real records/links, edits and deletion; document sync direction |
| A7 | Remote routes | Explicit eligibility and cost authorization; no silent paid fallback |
| A8 | Bridge V1 | Map all applicable requirements to frozen-version evidence |

## Appliance

Select compatible host after runtime, OS, RAM, driver and price verification. Test at least two concurrent authorized LAN clients, encrypted authenticated transport, unknown/revoked client rejection and service interruption. No uncontrolled management API exposure.

## Comparative experiments

Use at least 20 distinct tasks and three repetitions per condition where feasible. Compare at matched correctness criteria, not merely equal token counts. Record outcomes, context, latency, cold/warm start, tokens, idle draw, wall-meter Wh per successful task and failed attempts. Track cost including amortization and electricity. Do not manufacture unavailable cloud energy/water values.

Every evidence entry should include date, version, environment, procedure, expected and observed outcomes, elapsed time, source digest and limitations. Independent reproduction requires a new actual run.
