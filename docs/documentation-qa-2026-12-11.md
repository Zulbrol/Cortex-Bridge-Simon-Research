# Portfolio revision — December 11, 2026

| Check | Scope |
|---|---|
| Language chooser | Ten destinations; 19 base Markdown documents × nine localized editions. Supplementary documents are not counted as complete ten-language editions. |
| Brazilian Portuguese | All 19 localized Markdown documents and Portuguese entry README reviewed against the English reference. Corrected technical wording, evidence links and currency units; retained unsettled acceptance claims. |
| Arabic and Urdu | 38 localized Markdown files edited. 76 local Chromium render checks at 360 px and 1280 px. Checked direction, titles, tables, displayed code/hash blocks, images and local links. This is not independent native-language or GitHub mobile app certification. |
| PDF | Separate Brazilian Portuguese edition, eight searchable pages; inspected page by page, with three original screenshots and ten original URLs retained. English PDF v0.3 untouched. |
| Media | Ten sidecar WebVTT tracks, seven timed segments per track matched to the 16.32 s silent video; bilingual screenshot descriptions (EN / PT-BR). The GitHub embedded player does not load separate tracks automatically. |
| Evidence | Three Simon R02 bench checks reproduced; Windows operator observations identified separately. Corrected a truncated SHA-256 reference for the published Cortex text/PNG log. |
| Integrity | The frozen SHA-256 manifest and original evidence files are unchanged. A second manifest identifies the actual public bytes, including sanitized excerpts and localized additions. |

From the repository root, run `python3 tools/verify_portfolio.py` for frozen translation coverage, selector and relative local-file targets, and both manifests. For external references, retain original citations rather than treating a reachable URL as verification of a technical claim. Raw logs remain original; the new evidence has a [Portuguese explanation](../evidence/simon/memory-r02/LEIA-ME.pt-BR.md).

**Open:** human specialist review (especially Arabic/Urdu), localized editions of the PDF and screenshot descriptions beyond the languages noted above, and any new test/device acceptance outside the [evidence register](evidence.md).
