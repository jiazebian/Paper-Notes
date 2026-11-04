# Explanation depth and evidence standards

Use these standards with the English paper/concept templates. The Chinese standards describe the same contract.

## Before writing

Identify the paper and actual version. Inventory the task, inputs/outputs, constraints, modules, information flow,
training signals, inference path, figures, tables and numbered equations before arranging the note.
Record actual source coverage; unavailable full text or supplements remain explicit gaps.

## Method explanation

The main note must stand alone; concept links provide further reading and never replace a module explanation.
Use `## Core contributions` with a third-level section for each actual contribution; do not prescribe a fixed count
or promote every standard component to a novelty. Start with the overall information flow, then connect each
contribution's problem, mechanism, inline math and symbol explanations, relevant figures/tables, experimental tests
and boundaries in that contribution's section. Do not create independent mechanism/equation/figure chapters.
Place key math where its mechanism is first explained, architecture figures near the mechanism, and results near
the claim they test. Shared setup, system diagrams and the cross-contribution training loop may remain separate.
State missing necessary math or direct tests rather than inventing evidence. Contributions need not each have a figure, and omitted plots need no explanation.
Explain each functional core module separately within its contribution, using fourth-level headings when useful.
For each module provide evidence anchors, the subproblem, inputs and temporal semantics, at least two ordered
mechanism steps, outputs and downstream consumers, training/inference behavior, and assumptions/failure boundaries.
Then trace a training batch, losses and gradient paths (including stop-gradient), and the deployed inference loop.
Do not add a coverage inventory or enumerate incidental figures/equations.
When reorganizing an existing note, preserve its sources, numbers, equations, assets and user annotations.

## Figures, tables and equations

Select only evidence that clarifies core mechanisms, main results or discriminating ablations. No figure quota is required per paper or contribution. Omit repeated sweeps, scene illustrations and incidental plots without enumerating them. Explain selected visuals beside the claim: necessary elements, key relationships/trends, evidential role and relevant limits. Natural prose is preferred over mandatory five-field labels. Do not ignore material counterevidence when selecting important results.
For key tables retain needed values and conditions, explain comparisons and fairness; identify omitted rows/columns of huge appendix tables.
For each key equation give its motivating problem, exact LaTeX, symbols and their sources, term-by-term roles,
connections to modules/other equations, and assumptions. Other numbered equations need not be enumerated.
Verify bound/free variables, limits, notation, expectations, gradients and stop-gradient against the source.
Keep blank lines around display math and use aligned blocks for long expressions. Do not invent absent math/images.

## Concepts and verdict

Mechanism concepts need inputs/outputs, ordered mechanism, mathematical form/training signal, inference behavior,
variants, failure boundaries and this paper's concrete usage with source anchors. Ordinary software/dataset terms may be concise.
After reading, write a brief independent research verdict immediately after the title: novelty, strongest evidence,
key gap/boundary and a learning/reproduction decision. Keep detailed arguments in the relevant later sections.
Separate author claims, evidence and inference; unchecked content is not a proven flaw. Explicit no-evaluation requests take precedence.

## Validation and modes

Full notes use the full template and depth validator. Quick, critique and equation modes retain their requested scope,
source, version and actual coverage; do not force a full-method template or overwrite a full note with a short one.
Structural omissions fail. English length measurements are warnings because Chinese thresholds do not transfer directly.
Automated checks cannot prove source accuracy or appropriate evidence selection; review key claims against the source manually.
Preserve annotations and valid existing material when repairing notes.
