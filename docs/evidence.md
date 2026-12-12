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

## December 10, 2026 — evidence bundle review

The supplied private evidence archive contains 120 entries, including its SHA-256 manifest. All 119 manifest entries matched their supplied hashes. Archive SHA-256 also matched the storage-provider metadata. Integrity verification establishes file consistency, not independent validation of test conclusions. The tests below were recorded during project development; they were not rerun in this review. [Selected public source records and digests](../evidence/README.md) are available.

| ID | Evidence file | Recorded result | Scope and limitations |
| --- | --- | --- | --- |
| S-02 | [Regression](../evidence/simon/regression.log), [UI](../evidence/simon/ui-check.log) | Six regression executions passed in 24.0 s; 33 render cases (11 surfaces × three widths) checked | Linux/Chromium candidate and controlled model responses; no native Windows acceptance |
| S-03 | [Faber excerpt](../evidence/simon/faber-excerpt.md) | Four tests passed; local Piper Faber produced 4.1 s PCM, first write at 326.3 ms | Test audio sink; not a physical speaker measurement or perceived quality assessment |
| C-05 | [MCP log](../evidence/cortex/mcp-retest.log) | Seven MCP tools exercised against a real local Gateway; recovery after missing checkpoint | Disposable workspace, zero model inference; not native UI verification |
| C-06 | [Text/PNG log](../evidence/cortex/text-png.log) | Controlled text request, PNG file integrity and explicit retry after failure | File delivery contract, not verified AI image generation |
| B-02 | [Pytest excerpt](../evidence/bridge/pytest-excerpt.md), [Recovery](../evidence/bridge/recovery.log) | Ten pilot tests passed; Gateway process stopped/restarted, Bridge returned 503 and recovered without replay | Real local listener; controlled inference; not final Windows acceptance |
| I-01 | [Isolation log](../evidence/integration/isolation.log) | Four PASS groups for client identity, overlapping requests, explicit retry and UI separation | Real local services and browser UI; controlled model output |
| S-04 | [05C log](../evidence/simon/05c.log) | Scheduling, cancellation, recovery and durable results | HTTP bench; zero model POST |
| S-05 | [05D log](../evidence/simon/05d.log) | Opt-in memory, persistence, forget and storage failure checks | Bench; Obsidian and native acceptance pending |

An earlier integrated identity log records a failed assertion. The December retest records passes within its bench scope; this does not establish that all deployed builds are fixed. The historical 21/26 Bridge milestone is not a fresh acceptance tally. Actual offline model inference on the frozen stack, physical audio, native Windows acceptance, external provider integration and secure LAN deployment remain open. Local AI image and video generation are excluded from acceptance on the current development hardware.

The supplied evidence includes a 16.32-second Simon candidate interface recording and captures, now [published](../media/README.md). The Cortex and Bridge PNGs reproduce logs, not native UI. The raw archive remains private. An earlier Simon report records a legacy Agenda assertion failure; the subsequent six regression executions passed in their own scope, not as proof of all versions.


## What is not yet evidenced here

- Current complete Cortex–Bridge–Simon integration on the user's computer.
- Current Windows executable installation, Linux deployment or secure multi-device LAN operation.
- Measured energy or water savings, total-cost savings or independent security assurance.
- Current native Cortex/Bridge UI recordings and continuous end-to-end real-model demonstrations. Selected Simon candidate captures, video and bench logs are now published.

## Evidence requirements for future updates

For each test, retain a version/commit, date, hardware and OS description, model and routing mode, task input (synthetic data), expected behavior, observed outcome, elapsed time, and redacted supporting logs. Record failures and skipped tests as well as passes. Avoid publishing credentials, personal data, private file paths or internal network details.

A result should be called independently reproduced only when another run with the recorded procedure actually verifies it. New evidence may supersede the historical baseline above.

## December 11 — Simon R02 follow-up

[Fresh bench logs and separate Windows operator observations](../evidence/simon/memory-r02/README.md). This update partially addresses the previous gaps for native installation, memory persistence and Obsidian. It does not establish a complete Windows, voice or offline-inference acceptance.

## December 12 — handoff, not a new evidence bundle

[Checkpoint CP12-01–CP12-08](checkpoint-2026-12-12.md) records reported methods, results and limitations, plus a checklist of required supporting records. A subsequently supplied archive was accessed locally: its ZIP digest and all four original media digests matched, and the captures and sampled video frames were inspected. The provenance record is in CP12-08. The binary media are not hosted here; execution logs and package identifiers remain pending. The December 10/11 logs do not prove these new observations; the newly verified source digests identify archive members only, not public media. No independent test reproduction is claimed.
