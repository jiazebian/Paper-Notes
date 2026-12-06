# Close reading: understand design rationale, implementation and argument

Use for `reading_mode: full` together with the entrypoint's shared constraints. This guide is self-contained; loading the overview guide first is unnecessary.

## Move from ideas to details

Explain the concrete problem, prior limitations, core intuition and operations before formal definitions, symbols and derivations. Depth comes from fuller explanation and verification, not denser terminology or longer sentences.

Establish necessary inputs/outputs, representations, model types and task setup. Trace key predecessors, inherited component roles and interfaces, and why the new design depends on or changes them. Distinguish method foundations from comparison baselines.

Explain important innovations through difficulty, intuition, implementation and their role in the whole. Analyze rationale, necessity and alternatives discussed or tested in the paper. Explain actual dependencies, parallel roles or complementarities without inventing the authors' discovery sequence.

## Mathematics, implementation and the complete process

Develop core modules, necessary modeling and key derivations. Motivate equations before explaining symbols, origins, terms and upstream/downstream connections. Label added derivations and simplifications.

Connect data sources, objectives, supervision, parameter updates, training, inference and their differences. Include shapes, hyperparameters and settings when they affect understanding or reproduction rather than inventorying everything. Adapt to non-training papers' actual mechanisms and arguments.

Select visuals that explain mechanisms, support main conclusions or distinguish alternatives. Explain necessary elements, observations and meaning locally instead of cataloging every equation and figure.

## Evidence and conditions

Verify meaningful numbers, metrics, comparisons, ablations and statistical interpretation, separating author claims, evidence and inference. Place evidence by relevance without requiring a separate test or boundaries paragraph for each innovation.

Explain assumptions needed for key formulas, derivations and conclusions, and clear limits affecting use. For especially detailed understanding, critique or reproduction, further examine relevant theoretical boundaries, evidence gaps and reproduction conditions. A deep question about one mechanism does not require an unrelated comprehensive audit.

Place conditions where readers need them: prerequisites changing an operation's meaning belong with the operation; other conditions belong in the relevant argument after explaining the mechanism. Avoid recurring rigor-only disclaimers or searching for a flaw in every design.

Consult [quality guidance](quality-standards.en.md) for finer mathematical, data-flow or experimental-protocol checks when needed.

## Completion criteria

Readers can explain the design reasoning, follow key modeling and derivations, describe component connections and execution, and understand why the core argument supports its conclusions. Identify key unspecified, untested or inaccessible material without inventing details.
