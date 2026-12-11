# Simon R02 — conversation memory and Obsidian

## Reproduced on December 11, 2026 (UTC)

| Test | Observed | Limits |
|---|---|---|
| [HTTP + storage](memoria_http.log) | Facts persist across host restart; selection by relevance; correction, forget, opt-out and storage limits checked. | Real local Python host and SQLite; synthetic prompts and a Bridge test double. Timing covers retrieval only, not a generated answer. |
| [Workspace → Bridge request](memoria_conversa.log) | Opt-in via real UI; after restart the relevant facts were supplied to the next request. | Linux/Chromium benchmark; the test double returned a record of the context; no Qwen inference in this reproduction. |
| [Workspace → vault](obsidian_memory.log) | Created two notes and one real Markdown link; checked rename, forget, conflict protection and preservation of unrelated notes. | Synthetic vault. This bench test does not open the Obsidian desktop app. |

## Reported native Windows acceptance in the same session

The R02 Windows executable was installed alongside the earlier application and launched. In separate restarted sessions, the operator confirmed that the assistant recalled a stored identity fact and identified a project's rain sensor once the inquiry used the stored spelling. A spelling variation initially triggered a clarification. After deleting the project record, the assistant did not return the rain-sensor fact. The operator also opened an isolated two-note vault in the Obsidian desktop app and confirmed the graph test. The original private conversation and desktop capture are not published; these are operator observations, not independently replayable Windows logs.

Still open: typo-tolerant retrieval, natural physical voice interaction, latency on the real model and full product acceptance. In particular, the operator rejected the current voice quality and flagged interface defects. No Windows-wide acceptance, verified offline routing audit or image-generation benchmark is claimed here.

Windows build archive identifier (SHA‑256; package not distributed in this repository): `998ed07e305549e23c9d35b32b37d04be7ab09a22f15c61cbf2cdcba630c3ac8`.
