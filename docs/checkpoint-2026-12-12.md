[English](../README.md) · [Português (Brasil)](../i18n/pt-BR/docs/checkpoint-2026-12-12.md) · [Languages](../i18n/README.md)

# Development checkpoint — 2026-12-12

> **Technical handoff report, not independent evidence.** Results were reported in the December 12 handoff, not rerun in this review. The public reference tree contains no corresponding R05 logs, captures or package hashes. The supplementary archive was subsequently verified locally; its binary media are not published here. No final release is claimed.

Reported environment: Simon Crystal Windows, Moldura R05; locally installed Bridge; native Cortex/Goose; local Qwen profile. Hardware, exact versions of other components, model parameters and individual test timestamps were not supplied. The date identifies the checkpoint, not necessarily every test.

## CP12-01 — Simon quick responses and voice

- Local catalog: 5,206 ways to request quick responses, retaining all 1,210 previous forms. Request variants, not 5,206 unique answers. Separate deterministic Brazilian Portuguese calculator.
- HTTP test of one conversion: 49 ms, without a model.
- Voice recognition: interruption after a brief pause in the greeting was corrected.
- Local greeting audio reached the device at a median of approximately 58 ms after recognition, in a silent test. Not end-to-end acoustic latency or a quality assessment; sample size unavailable.

## CP12-02 — Local Bridge and concurrency

| Reported measurement | Method and limitation |
|---|---|
| 54.218 → 7.156 s | Controlled follow-up on the same Windows system, correct answer, context preserved. |
| 3.391–3.922 s | Three real follow-ups via Bridge after installation, warmed Qwen. |
| ~170 ms | Local competing-request rejection, explicitly not started; Cortex retried successfully later. |

Simon and Cortex share one Bridge process and one Qwen slot. No forwarding of questions to other services was reported. This does not imply simultaneous inference or independent traffic auditing. Cold history reading remains slow. No cloud benchmark comparison or universal latency claim.

## CP12-03 — Real queue and Agenda

- Authenticated identity-scoped queue read in Simon, own metadata only; no other app's content/results. Empty differs from unavailable; local history separate.
- Internal Agenda: CRUD, cancellation and restart in a disposable database. With a real clock, triggered a local Bridge health GET; diagnostics in Activity, Operations and Audit.
- Agenda does not execute arbitrary tasks. Not comprehensive security or concurrency validation.

## CP12-04 — Cortex → Bridge MCP

Installed stdio integration, three read-only operations: health, models and Cortex's own usage. Reportedly tested in the native Goose client with an isolated profile and installed Bridge. Not Codex MCP; no write, delegation or cancellation.

## CP12-05 — Dashboard and routing

Credential registration, verification and explicit activation are distinct. Local Qwen needs no key; local activation tested using real service health and a disposable database.

Gemini, Gemini CLI and OpenRouter are not active in this profile. External routes disabled, no hidden external fallback reported. Future providers require eligibility under their terms, authorization and pending tests. No account data. Independent traffic audit remains pending.

## CP12-06 — Memory, Obsidian, maps and attachments

- Active memory and disposable Obsidian vault synchronization: greeting-before-name corrected; persistence in new session; Faroal/Foroal spelling approximation without mixing ambiguous names; forgetting removes note and link. Some checks examine sent context, not inference.
- Memory graph distinct from the observed Simon → Bridge → private route map: 3 nodes, 2 edges, 0 edges during simulated disconnection; Edge at 390 px.
- Synthetic TXT read by real Qwen in 24.45 s. Invalid cases, removal and resend without duplication tested; Portuguese UTF-8 warning corrected. Not proof of all formats.

## CP12-07 — Partial acceptance

- Installed executable: `--ui-test` and `--ui-test-hud` returned exit code 0; three reopenings without orphan processes. WinError 10053 when leaving a screen addressed and retested, according to the report.
- Isolated Edge with installed assets: centered search and no composer jump at 1440×900 and 960×680.
- Native visual acceptance on both monitors and complete extended use not closed. Voice quality, acoustic latency, integrated frozen-version acceptance, network audit, secure LAN and environmental measurements remain open. Local image/video generation excluded on this hardware. No final release.

## CP12-08 — Supplemental screenshots and isolated Edge endurance

The handoff supplement describes three Windows installed-interface captures: Memory with a separate Bridge map, detail of the private local route, and the collapsed sidebar. Memory names and links are synthetic, from a disposable database; Bridge state is reportedly obtained through real local read-only queries. The browser supplied WebP conversions, not the original PNGs.

The isolated Edge endurance test reportedly passed 7 cycles over 100.2 s at simulated viewports 1440×1000 and 960×740, checking the graphs and sidebar transition. These are separate from the earlier 1440×900 and 960×680 checks. No prolonged native WebView2 acceptance, actual dual-monitor DPI validation, inference or final acceptance is established.

**Supplementary archive review (12 December).** The subsequently supplied `Evidencias-Simon-R05-20261212.zip` (1,523,171 bytes) was accessed in the working environment. Its SHA-256 matched the supplied value: `991231489d9e9479dcbc65bb9be74f3d024d1ea33fc1a867c441f79ea35de2be`. All four media hashes matched the internal LEIA-ME.md. Its own SHA-256 is `0bf1d3d0396836ea48fd0d27a69cb5fd60204a41b04413760d7f3260c2288259` (1,347 bytes). PNGs decoded successfully (1440×1000, 980×144, 1440×1000 respectively; RGB; no metadata keys reported by the decoder). FFprobe measured a single VP8 video stream, 1280×900, 25 fps, duration 10.320 s, without an audio stream. Visual inspection of all three captures and sampled video frames showed the separate graphs, three synthetic memories/two links, sidebar states and private route display. No obvious personal data was observed in the inspected views. This verifies media consistency and observable UI, not the underlying network claims, seven-cycle test assertions, inference, native WebView2 acceptance or physical DPI. The 7-cycle/100.2 s result remains a reported test, distinct from the short recording.

| Original archive member | Bytes | SHA-256 |
|---|---:|---|
| `simon-01-memoria-e-rota.png` | 342790 | `3585a94474ded8bc163b6655c004d20fd94e3d313d6e3ce0ac3313367fcc2613` |
| `simon-02-rota-bridge.png` | 29070 | `4f3e7ae37e3438744243faf12bb0a00227a0d37f5e9dbf042b20c61bc242c32e` |
| `simon-03-barra-recolhida.png` | 312100 | `adf30331d89b67c179ba154e9b7ffd5dd3abdb40ce58e9e9458937769c8c32f8` |
| `simon-windows-memoria-bridge.webm` | 864716 | `82671624ec2ecd8d737ad0d26e8df747c734c5e2906891d1af6b526013e9889f` |


These digests refer **only to the original archive members verified locally**, not WebP conversation previews or GitHub-hosted files. The binary transfer interface does not accept the locally verified files directly; the PNGs, WebM and ZIP have not been published. Only this documentary provenance record is included. A sanitized original-media upload with byte-for-byte readback is pending, as are the endurance log, cycle assertions and timing method. No new public-file manifest entries are asserted.

## Supporting records required

Requests for material, not existing files. Sanitize before sharing: no keys, emails, private conversations, personal paths, account data or internal network details. Use synthetic data.

| ID | Material |
|---|---|
| CP12-01 | Variant counts/export and previous catalog comparison; timed HTTP log; pause test and device arrival samples (N, median, method). |
| CP12-02 | Paired 54.218/7.156 s logs and three follow-ups with synthetic inputs/outputs, correctness, context, cold/warm state; per-client rejection/retry and route/slot evidence. |
| CP12-03 | Identity/metadata and empty/unavailable tests; Agenda CRUD, restart, cancellation and real GET; Activity, Operations and Audit records. |
| CP12-04 | Sanitized stdio transcript in isolated Goose, three operations and results; installed Bridge identifier. |
| CP12-05 | Health, explicit activation, disabled routes logs; sanitized dashboard capture; network egress audit. |
| CP12-06 | Separate context/inference logs; synthetic vault before/after forget; both graph captures at 390 px; timed TXT and invalid/resend logs. |
| CP12-07 | Package versions/hashes, environment/hardware, commands; CLI outputs, process/reopening records and 10053 retest; Edge captures at both resolutions, native dual-monitor recording; extended use and physical audio tests. |

Each record: timestamp/time zone, real version/commit, OS, hardware, model/route, method, expected/observed result, duration, sample, failures and limits. Hashes only after files are received. Distinguish controlled tests, transmitted context and real inference.

## Historical references

[Acceptance matrix](status.md) · [Evidence register](evidence.md) · [Architecture](architecture.md) · [Earlier R02 logs](../evidence/simon/memory-r02/README.md) · [Validation](validation-plan.md) · [Historical media](../media/README.md).

These references do not prove R05. Historical PDFs, logs, media and manifests remain intact.
