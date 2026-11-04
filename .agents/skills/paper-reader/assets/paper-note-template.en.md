---
title: "{Title}"
method_name: "{MethodName}"
authors: [{Authors}]
year: {Year}
venue: {Venue}
tags: [{tags}]
zotero_collection: {actual_relative_category}
image_source: online
source_version: "{Actual version or not applicable}"
reading_scope: "{Full text/supplements read and gaps}"
reading_mode: full
language: en
note_structure: contribution-centered
created: {date}
---

# Paper note: {Title}

## Research verdict

> **Decision**: {What to learn, whether to reproduce, and why.}

- **Actual novelty**: {Verified difference from prior work, with anchors.}
- **Strongest evidence**: {Result and comparison conditions.}
- **Key gap and boundary**: {Verified limitations or unchecked items.}

## Metadata

{Verified authors, institution, date, actual sources/version and publication status.}

## Problem and reading guide

{Task inputs/outputs, timing, constraints, criteria and gaps. Explain the overall information flow and relationships between contributions. Shared experimental setup may appear here.}

## Core contributions

### {Contribution: concrete mechanism or claim}

<!-- Repeat for actual contributions without prescribing a count. Keep mechanism, math and evidence together. -->

**Core claim**: {Problem addressed, change from prior work, evidence anchors.}

#### {Mechanism and necessary components}

{Each functional module needs subproblem, inputs/time semantics, ordered mechanism steps, outputs/connections, training/inference and assumptions/failure boundaries. Separate module subheadings may help.}

{Place key math where the transformation is explained.}

$$
{Exact equation; aligned blocks for long expressions}
$$

{Symbols and sources, term-by-term roles, gradients, and connections back to this mechanism. State why when standalone math is not applicable.}

#### {Diagram and experimental test of this mechanism}

![Figure {N}]({url_or_local_path})

{Select only important visuals or table values that explain this contribution. Use natural prose to connect their elements, observations, support and limitations. Omit repetitive/incidental plots; do not enumerate every figure or require an image for every contribution.}

**Boundary and judgment**: {What the evidence supports and what remains unverified.}

## Training and inference loop

{Connect the contributions: one batch, losses and updates, stop-gradients, shared parameters, deployment paths, costs and error propagation. Reference local equations rather than collecting them again.}

## Limitations and reproducibility

{Cross-contribution limitations, source-anchored inferences, code/resources, details and risks.}

## Related notes and concepts

- [[{PriorWork}]]: {Specific relationship.}
- [[{Concept}]]: {Role and local explanation.}

## Quick reference and self-test

> [!summary]
> Problem: {Problem}; contribution: {Mechanism}; evidence: {Result}; boundary: {Limitation}.

1. {Why this contribution?}
2. {How does its equation implement the mechanism?}
3. {What does its figure support?}
4. {Which ablation distinguishes the explanation?}
5. {When does it fail or require evidence?}
