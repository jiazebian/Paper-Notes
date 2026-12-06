# Batch paper-note orchestration

Read [runtime](../_shared/agent-runtime.en.md), resolve OUTPUT_LANGUAGE/TEMP_DIR and load effective configuration.
Use the actual RECOMMENDATION_PATH supplied by the previous stage; resolve an unambiguous dated file for standalone runs.
Check the enriched input and recommendation exist before continuing.

## Select and read

Select only Must read papers. Match existing notes by arXiv identity and title/method name, excluding concepts/assets/MOCs.
For each selected paper, invoke [paper-reader](../paper-reader/SKILL.md) with its actual source/version and an explicit close-reading request in batch mode.
Templates are optional. Preserve annotations and useful facts, explain design dependencies in a connected narrative, and review source accuracy, actual scope and depth manually before reusing or saving notes.
The optional file checker does not certify reading depth. Report inaccessible materials and remaining work; never silently skip a must-read paper.
Reuse existing concepts; maintain concepts separately only when requested. Defer per-paper MOC/Git to this outer batch.

## Backfill and finish once

Use `python backfill_links.py --recommendation "{RECOMMENDATION_PATH}" --notes-dir "{NOTES_PATH}"` after identity checks.
Check unmatched entries and ensure Reading priorities links use the actual note names; keep existing language/annotations.
Refresh concept and paper MOCs once after all papers, only when enabled, with `--output-language en`.
Git follows effective configuration and existing authorization. Detect the repository with rev-parse; stage only this task's
files and inspect the diff, never the whole Vault. Push only when enabled/authorized with a usable remote.
Report must-read total/completed/remaining, generated/repaired/reused notes, concepts, links and separate MOC/commit/push outcomes.
Follow the reader's goals and writing discretion; do not impose fixed templates or content quotas here.
