# Paper discovery and publication evidence

Shared by daily-papers, daily-papers-fetch, daily-papers-review and literature-survey. This is agent guidance, not a claim that the existing fetcher supports journal search.

## Routing

- Daily updates and recommendations within the past calendar month: daily-papers, primarily arXiv with Hugging Face Daily Papers / Trending as discovery aids.
- Topic surveys, research-direction exploration, and comparisons over the past one or two years: [literature-survey](../literature-survey/SKILL.md). Prioritize journals and include relevant leading conferences. Follow an explicit journals-only request.
- Route longer windows to topic search rather than increasing the daily fetcher's `--days` to a year. Honor an explicit long-range arXiv-only request, using topic queries and time slices.
- For intermediate windows, route by purpose. Time defines the search window; publication status defines the evidence category. Recent published papers qualify too; older preprints may be explicitly labeled background or supplements.

## Dates and coverage

Use the user's timezone and client date. Record inclusive start/end dates and date semantics before searching. A month means a calendar-month lookback, clamping an unavailable day to month end; an explicit 30 days means 30 days. Current Trending cannot reconstruct historical popularity.

Distinguish preprint first submission from updates, and first online publication from issue dates. Filter by first submission for preprints and first online publication for published papers, retaining other verified dates. Search crawl dates, HF recommendation dates and arXiv identifiers are not publication dates. Record date precision; unresolved boundary cases belong in a pending-verification list rather than strict-window results.

The current `fetch_and_score.py` retrieves at most 3,000 newest papers in configured arXiv categories without full-window pagination. Single-day arXiv mode relaxes dates; HF results lack a common publication-date filter.

- Treat results as candidates. Verify every candidate's date before scoring, remove out-of-window entries, and resolve unknown dates. Rebuild the request with a fresh `run_id` after filtering, then score every candidate using the new indices; do not reuse stale reports.
- Apply the same date semantics to all sources. If announcement delays are acceptable, separately label earlier submissions recently recommended rather than calling them new that day.
- For monthly or coverage-sensitive requests, supplement with topic/date arXiv searches split by subtopic or time. Record coverage, truncation and failures; label incomplete recall explicitly.
- Report source failures and reduced coverage. Zero results do not establish absence of research.

## Sources and versions

Verify formal publication on journal/publisher pages, official proceedings or formal acceptance records. Topic-dependent journal candidates include JMLR, JAIR, TMLR, Artificial Intelligence, TPAMI, T-RO, IJRR and RA-L; include relevant general-journal research. This is not a fixed ranking or a substitute for judging evidence.

Relevant conferences may include NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV, CoRL, RSS, ICRA and IROS. PMLR is a publishing platform. OpenReview hosts submissions, rejections, workshops and accepted papers: verify venue, track and status rather than inferring acceptance from the domain.

Use search engines and scholarly indexes for discovery and citation tracing; ground important claims in primary papers and publication records. HF popularity is a discovery signal. An arXiv copy supplies text, not proof of formal publication.

Link preprint, conference and journal versions using DOI, arXiv ID, or normalized title/authors. Record substantive journal extensions separately with their relationship explained. Preserve the version actually read; do not double-count versions as independent evidence.

## Evaluation and records

Separate topical relevance, scientific evidence, publication status and personal feasibility. Venue and citation counts alone do not prove quality or novelty. Claims of first/latest/unexplored require targeted verification.

Surveys must not inherit the daily script's keyword hard exclusions, popularity boosts, recommendation-history exclusions or day-scaled top-N. Use the user's background to explain concepts and assess feasibility, not to exclude unfamiliar methods.

For each core work record title, authors, primary links, read version, dates and precision, publication status, venue/track, DOI/arXiv ID where known, and reading scope. Mark unverified status explicitly; never invent metadata.
