# Batch paper-note orchestration

Read [runtime](../_shared/agent-runtime.en.md), resolve OUTPUT_LANGUAGE/TEMP_DIR and load effective configuration.
Use the actual RECOMMENDATION_PATH supplied by the previous stage; resolve an unambiguous dated file for standalone runs.
Check the enriched input and recommendation exist before continuing.

## Select and read

Select only Must read papers. Match existing notes by arXiv identity and title/method name, excluding concepts/assets/MOCs.
Run `python ../paper-reader/scripts/validate_note_depth.py "{NOTE_PATH}"` on existing full notes before reusing them.
For every selected paper, invoke [paper-reader](../paper-reader/SKILL.md) with its actual source and requested version,
the English full-note template, quality standards and batch mode. Preserve valid content and annotations while repairing
missing depth. Organize each contribution as a connected explanation of its mechanism, equations, figures and tests,
following the reader's shared contract. Select important figures/tables only; do not add coverage inventories or explain every plot. Explicitly report inaccessible source material and remaining work;
never silently skip a must-read paper.

Do not pre-create concepts from the entire recommendation. Maintain concepts encountered during actual reading,
using the deep mechanism template when applicable. Keep the main note self-contained. Validate each full note and
each mechanism concept after writing; manually review evidence and coverage. Defer per-paper MOC/Git to this outer batch.

## Backfill and finish once

Use `python backfill_links.py --recommendation "{RECOMMENDATION_PATH}" --notes-dir "{NOTES_PATH}"` after identity checks.
Check unmatched entries and ensure Reading priorities links use the actual note names; keep existing language/annotations.
Refresh concept and paper MOCs once after all papers, only when enabled, with `--output-language en`.
Git follows effective configuration and existing authorization. Detect the repository with rev-parse; stage only this task's
files and inspect the diff, never the whole Vault. Push only when enabled/authorized with a usable remote.
Report must-read total/completed/remaining, generated/repaired/reused notes, concepts, links and separate MOC/commit/push outcomes.
The reader's template and quality standards are the sole writing contract; do not duplicate row-count or content quotas here.
