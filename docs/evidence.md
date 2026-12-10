# Technical evidence register

Status: preliminary documentary review, December 2026. Figures below are historical results reported by the project's existing technical documentation, not independent reproductions performed for this public repository. Original source repositories remain separate. Raw benchmark JSON files referenced in the Cortex README were not present in the accessible repository tree during this review.

| ID | Source document (internal) | Documented observation | Scope / limitation |
| --- | --- | --- | --- |
| C-01 | Cortex README, 18 Oct 2026 | Interface suite: 943 passed, 18 skipped, 6 timeouts; serial rerun of related files: 80/80 passed | Historical test report; not a fresh test of the current release |
| C-02 | Cortex README, 25–26 Oct 2026 | 57 Python tests passed; 135/135 focused Rust tests; 3/3 MCP tests; 15/15 focused UI tests | Historical component checks; not end-to-end security or product certification |
| C-03 | Cortex README, 26 Oct 2026 | Local MiniCPM-o 4.5 9B coding battery: 13/19 checks, 2/5 tasks, 51.21 minutes, 14 calls, 1,421 output tokens; no remote API calls reported | Small synthetic tasks on the development machine; material accuracy and latency limitations |
| C-04 | Cortex README, historical Qwen 3.5 4B baseline | 17/19 checks and 4/5 tasks before disclosure of failed cases; 19/19 after feedback; 21.4 minutes reported for the five-task run | Corrected results are not blind results; not comparable to general cloud model capability |
| B-01 | Bridge README, local pilot 0.1 | Local API, token-based access, dedicated local routing through Cortex and a local image-generation workflow described | Loopback-only pilot; image availability conditional; no independent integration run in this review |
| S-01 | Simon historical README and ARCHITECTURE.md | Desktop voice interface, task controls and local Cortex text fallback documented; historical voice path uses a remote provider | Earlier architecture under the JARVIS identity, not proof of the latest Simon release |

## What is not yet evidenced here

- Current complete Cortex–Bridge–Simon integration on the user's computer.
- Current Windows executable installation, Linux deployment or secure multi-device LAN operation.
- Measured energy or water savings, total-cost savings or independent security assurance.
- Authentic current screenshots, continuous demonstration recordings and sanitized raw logs.

## Evidence requirements for future updates

For each test, retain a version/commit, date, hardware and OS description, model and routing mode, task input (synthetic data), expected behavior, observed outcome, elapsed time, and redacted supporting logs. Record failures and skipped tests as well as passes. Avoid publishing credentials, personal data, private file paths or internal network details.

A result should be called independently reproduced only when another run with the recorded procedure actually verifies it. New evidence may supersede the historical baseline above.
