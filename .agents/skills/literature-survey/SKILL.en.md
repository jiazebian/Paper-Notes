# Literature surveys and research-direction exploration

Read the [language rules](../_shared/language.md), [runtime](../_shared/agent-runtime.en.md) and [discovery policy](../_shared/paper-discovery.en.md). Run the shared configuration helper to resolve effective paths.

## Establish the stage before searching

Distinguish exploring possible directions from surveying an already selected question. In exploration, read the user's background and constraints first, map broad areas and comparison dimensions, and retain multiple possibilities. Do not turn an example model into a chosen topic or immediately launch many narrow queries. Search once the scope supports a meaningful strategy. If the user asks to discuss or audit the workflow first, finish that stage and await continuation.

In this project, read `PaperNotes/knowledge_inventory.md` when present. Respect distinctions between learned, explained and in progress. Use this background for explanations and feasibility, not hard exclusions. Mark unknown compute, time, data and experiment access as unknown; ask only when needed for the next decision. Do not assume large-scale training or real robots are available.

## Search and evidence

Before searching record purpose, scope, dates, inclusion/exclusion criteria and planned sources. If the user requests one or two years without exact dates, a disclosed two-year window ending on the client date is reasonable; do not substitute a one-month window.

1. Prioritize relevant journals and include relevant leading conferences, following the shared policy. Do not pad a journal quota with irrelevant papers. Honor journals-only requests. Use arXiv mainly for the past month's developments, accessible text and version links. Label older unpublished work as supplementary; retain user-specified seeds with any scope exception stated.
2. Expand across questions, methods, tasks and synonyms. Record actual queries, access dates, sources and coverage. Begin broadly rather than treating one model name as the entire field.
3. Trace core papers' references and later citations. Label out-of-window foundations as background and exclude them from window counts. Verify discoveries against primary sources.
4. Verify status, dates, versions and duplicates; record exclusions and inaccessible material. Existing daily fetching/enrichment scripts depend on arXiv and cannot handle arbitrary DOIs or replace journal searches. Read formal papers through available web/PDF tools; narrow claims when full text is unavailable.
5. Use abstracts for screening. Read relevant methods, experiments and limitations in the full texts supporting central judgments, recording reading scope. Do not call abstract screening a close reading. Use paper-reader for requested individual notes, preserving formal sources and the version actually read.

Do not run the daily recommendation pipeline, day-scaled top-N, history exclusions or keyword blacklists as survey criteria. Do not automatically create close-reading notes for every candidate.

## Synthesis and research opportunities

Exploration delivers a direction map and tradeoffs while retaining several candidates. A focused survey organizes methods and evidence around the selected question. Compare task assumptions, data, models, objectives, online/offline interaction, metrics, compute, findings and limitations as useful. Do not rank results across incompatible protocols, data or budgets.

Separate demonstrated limitations, evidence-derived hypotheses and unverified novelty. For each candidate question explain what prior work achieves, the remaining issue, a falsifiable hypothesis, minimal experiment, baselines, controls, resources and failure criteria. Do not claim an unexplored gap without adequate related-work checks or promise publication.

Prioritize topics only when the user requests convergence. Connect recommendations to their background and resources without selecting a topic on their behalf.

## Save and report

Do not write files for an explicit discussion-only/no-save request. Otherwise honor the requested location; default to the matching existing domain under this project's `PaperNotes/` (`decision_model/`, `Embodied_AI/`, `RL+World model/` or `Multi_Agent_RL/`). Do not recreate `study_notes/`. Use a date and actual stage/scope in the filename; an undecided exploration must not be named after an assumed model. Preserve existing user content.

Record stage, actual dates, search log, sources, paper statuses, comparisons, evidence and unresolved questions. Disclose coverage and access limitations; limited searches are not exhaustive systematic reviews. Place primary-source links near the claims they support. Read back saved output, then report its path and main findings. Do not auto-commit Git; handle indexes only for applicable paper notes created during the run and when configured.
