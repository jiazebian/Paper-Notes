# Paper Reader: explain important innovations and how they work together

Follow the user's language and [runtime](../_shared/agent-runtime.en.md).
Run `python ../_shared/user_config.py` from this skill directory for effective paths and temporary storage.

## Scope and defaults

Use for requests to read, explain or analyze papers, including standalone arXiv links, PDFs, titles and Zotero items or collections.
A citation for another task does not trigger reading. Resolve ambiguous identity first; consult the [Zotero guide](references/zotero-guide.md) when needed.
Ordinary reading requests and bare links default to overview; explicit close-reading, detailed or in-depth requests use close reading.
User depth and length prevail. Critique, extraction and reproduction concerns are additional focuses; narrow requests receive only the requested scope.
Save by default unless the user requests chat only, no saving or another destination.

## What to identify while reading

Use these as internal reading questions, not a form to reproduce:

1. **Problem and gap**: the specific research subfield, whether multiple fields are combined and each field's role, application setting, research object and task, concrete difficulties and why existing approaches are insufficient.
2. **Method foundations and position**: the research paradigm, existing algorithm or system the paper builds on; key model inputs/outputs and existing component roles; what is retained, replaced or added, and where.
3. **Important innovations**: which ideas, designs or claims address which difficulties, and what they add over prior work. Distinguish claimed contributions, actual innovations and standard components. Do not assume one central idea or impose a fixed count.
4. **Relationships**: sequential dependencies, parallel subproblems or complementary roles; why the designs need to work together.
5. **Implementation and argument**: which explanations, equations, figures and experiments are necessary to understand or test those innovations.
6. **Whole system and learning value**: how the method operates, what the main evidence shows and which design ideas are worth learning; handle boundaries according to depth and user focus.

Distinguish the research paradigm, algorithmic framework, neural backbone and comparison baselines; a comparison method is not necessarily the framework being extended. Explain representations and model types when needed for understanding (such as state vectors versus images, or feedforward versus temporal models), and how they support the new design, rather than listing names. Explain inherited mechanisms enough to follow the contribution: for example, a claim to distinguish uncertainty types needs an account of which signals or model outputs estimate each. Verify dependencies in the paper and keep background proportional to understanding it. For papers without a single method foundation, identify the relevant research line or theoretical setting rather than forcing one.

The priority is explaining why these innovations were proposed, how they work, how they fit together and why the evidence is persuasive.

## Select the reading mode

Read only the selected mode's guide, rather than loading both by default:

- **Overview (`reading_mode: overview`)**: read the [overview guide](references/overview.en.md). Identify the specific research subfield and focus on how the authors analyze the problem, develop designs and combine innovations. Use necessary notation, equations and concise derivations to explain core mechanisms and training, alongside the main findings.
- **Close reading (`reading_mode: full`)**: read the [close-reading guide](references/full.en.md). Develop modeling, derivations, data flow, design rationale and experimental arguments, checking conditions needed for validity or reproduction when relevant.

Both modes use the shared explanation rules below and require complete reasoning. User scope, length and focus prevail; a detailed question about one mechanism does not call for a paper-wide boundary audit.

## Default note structure

Use this understanding order by default; choose content-specific titles. See the [outline](assets/paper-note-template.en.md).

1. **Where the problem comes from**: open with a short paragraph directly stating the research object and task, the specific research subfield or combination of fields, and the overall approach. Identify the research line or existing framework as needed, then explain concrete difficulties and prior limitations. Spread these facts across sentences as needed, without fixed fields or packing details into one sentence.
2. **Important innovations and how they form a method**: build on the opening's overall approach to develop the existing framework, foundational components, changes and relationships in a suitable order. Foundations may follow the problem or be integrated into the explanation; no separate section is required. This is the main body. At the start of the method section, embed every original algorithm or model architecture figure, including overviews and module details, and trace the inputs, connections and outputs to explain how data flows and how the modules work together to implement the core idea.
3. **How the whole method is trained and used**: connect the innovations. Overview uses necessary equations to connect data, key computations, training objectives, parameter updates and use; close reading further develops the details and rationale of the training/inference loop. Avoid repeating prior explanations. For theoretical, empirical or non-training papers, follow the actual research process and argument, adapting method, training and experiment sections accordingly.
4. **What the experiments show**: overall performance, comparisons and generalization. Place specific tests and ablations where relevant, without requiring a validation-and-limitations account for every design.
5. **What to learn from the work**: novelty, value and useful design ideas after establishing understanding. Develop limitations and open questions as needed for requested evaluation, critique or reproduction. Honor summary-only requests.

For each important innovation, explain the difficulty, intuition, actual operations and role in the whole method, ordering them for understanding. Arrange evidence and limits by relevance and depth, without attaching them to every innovation.
Clarify its role in the whole method and connect it to related innovations. Do not leave disconnected contribution lists.
Relationships may be sequential, parallel or complementary; do not invent a linear “one design creates the next problem” story.

## Build a connected explanation

**Directly describe the research and actual operations.** Actively extract the research object, task, method and findings from the source, organizing for the reader's understanding. Retain useful design reasons without inheriting the authors' section order, suspense or contribution language. Ground phrases such as “overcoming bottlenecks” or “a unified framework” in concrete objects, operations or results.
**Explain operations and meaning before naming them.** When introducing a method, component or new concept, use an explicit subject and verb to explain what is processed, how it is transformed and what results; explain its role in context and give necessary terms and symbols. For example, “improves temporal consistency” states a function but still needs an account of which quantities at which times are linked by what constraint. Familiar terms may be used directly. Explain necessary prerequisites at first use.
**Give each sentence one main relationship to explain.** Develop framework positioning, operations, novelty comparisons and applicability conditions separately rather than packing them into one sentence. Preserve causal links, references and continuity when splitting sentences.
**Explain the mechanism first; develop evidence and boundaries as needed.** The learning priority is how the authors analyze problems and design methods. Unless a boundary is particularly clear and affects understanding or use, do not insert qualifications, exceptions or disclaimers merely for rigor, or append routine limitations to every innovation. Close reading or explicit requests for especially detailed understanding, critique or reproduction warrant relevant conditions behind conclusions. State essential prerequisites promptly when they change an operation's meaning or whether the method can be used. Omitting irrelevant qualifications must not turn conditional findings into universal guarantees.
Motivate equations, explain them and return to their role. Place selected figures and numbers beside the claims they explain or test.
When explaining training or real deployment, prefer a concise data flow diagram showing how data passes through networks or modules, with intermediate quantities and mathematical relationships on key connections and differences between training and deployment made clear; do not repeat derivations already explained in the text.
Select visuals for mechanisms, main results or discriminating ablations, and explain necessary elements, observations and implications.
Keep the main note self-contained; concept links are further reading. Avoid unexplained sequences of terms, module names, formulas or numbers.
The close-reading guide links to detailed quality checks when needed; overview does not load those checks by default.

## Write for human readers (avoid AI-sounding prose)

Write notes for people trying to understand the paper. Use natural, accurate language that readers can follow, retaining necessary explanations and grammatical elements rather than sacrificing readability to brevity. These constraints apply to both overview and close reading:

- **Use complete, natural sentences.** Do not drop necessary subjects, articles, prepositions or connecting words merely to shorten sentences, or compress several operations into an awkward noun string. Readers should not need to supply missing words or guess references. In Chinese, retain necessary particles such as 的、地、得 and 了.
- **Explain mechanisms through actual operations.** Do not replace computational relationships with anthropomorphism such as “the loss forces the network to understand the task” or “the equation tells the model whom to trust.” Explain which quantities the loss constrains, how optimization changes parameters or how weights affect computation. Ordinary technical descriptions such as “the model predicts” or “the algorithm selects” are appropriate. If an analogy helps, follow it with the corresponding mechanism.
- **Use negative contrasts only for an actual correction or distinction.** Do not habitually write “not X but Y” or “the real key is not X but Y.” When readers are unlikely to confuse the concepts and no opposing claim has been introduced, state the operation or conclusion directly. When clarification is needed, identify the comparison and the concrete difference.
- **Make transitions express a specific relationship.** Contrasts, developments and summaries must reflect the surrounding argument. Remove stock phrases that add no information, such as “let us delve deeper,” “it is worth noting” or “this offers a whole new perspective.” Where a transition helps, state the problem left by the preceding design, the intermediate quantity used next or the specific judgment supported by the evidence.
- **Organize paragraphs around understanding.** Explain connected causal reasoning or derivations in coherent paragraphs; use lists for parallel comparisons or steps when useful. Do not turn every sentence into a bullet, repeatedly label points “core,” “essential” or “key,” or substitute slogans, elaborate parallelism or inflated adjectives for explanation.
- **Stop when the content is complete.** A brief ending may state supported findings or a specific reusable design idea. Do not force an uplifting conclusion or inflate a local improvement into a universal lesson, a transformation of the field or a declaration about the future. Do not repeat established points in grander language merely to supply an ending.

## Authorial discretion

Default to the reading priorities, content responsibilities and explanatory path above. Adjust headings, order, length and presentation for the reader's understanding without copying the template rigidly. Draw on the authors' argument when helpful; state the task and actual operations directly, and arrange motivation and mechanisms for understanding.
Merge repetition, simplify irrelevant details or use a better structure when needed; still fulfill the requested depth and connect innovations to one another and to evidence.
Discretion improves explanations; it does not excuse missing key explanations. Do not invent the authors' research history, discovery sequence or motivations.

## Execute, review and save

1. Check existing notes and obtain the actual requested version. Prefer arXiv HTML when useful, then PDF without changing versions. Verify core methods and findings even for overview; disclose limited access.
2. Understand the innovations and their relationships, then write to the selected depth rather than transcribing into a template.
3. Verify key formulas, numbers and judgments. Check that the opening directly states the research object, task, specific research subfield or interdisciplinary relationships and overall approach, and that readers can explain the underlying framework, inherited components, changes and key mechanisms. For mathematical or training methods, even overview must connect symbol definitions, key computations, concise derivations, training objectives and parameter updates rather than stopping at prose or a list of equations. Then review innovation relationships, prerequisites, visuals and the whole training/execution process. Check that new terms have explanations, sentences are not overloaded and qualifications do not interrupt mechanisms; remove disclaimers included only to sound rigorous. Length and headings do not establish quality.
4. Save UTF-8 with source, actual version, date, language, reading mode and scope. Use configured paths, preserve existing names/links, and prefer method names for new notes. Reuse categories or Zotero paths; use `_inbox/` if uncertain. Read back before claiming success.
   After generating the note, read it back to check that definitions, derivation steps and conclusions connect coherently; fix skipped steps, inconsistent symbols and redundant explanations. Then apply “Write for human readers” to check for awkward omissions, anthropomorphism replacing mechanisms, unnecessary contrasts, empty transitions and inflated endings.
5. Report the main understanding/judgment, actual path and material gaps concisely.

## Essentials and optional tools

- Separate claims, evidence and inference; anchor important conclusions and equations. Do not invent unspecified details or turn conditional results into unconditional guarantees.
- Abstract-only reading is not full reading. Preserve useful facts and annotations; never overwrite full notes with overview. Explicit rewrites may restructure while retaining important facts and limits.
- No-save also skips persistent attachments, concepts and library changes; alternative destinations receive only their required artifacts.
- Reuse reliable local or verified external images; consult [image troubleshooting](references/image-troubleshooting.md) when needed. Leave blank lines around display math.
- Reuse concepts by default; consult the [concept guide](references/concept-categories.md) for requested maintenance.
- Leave indexes and Git to explicit requests or outer workflows. The optional `scripts/validate_note_depth.py` checks basic files, not depth or narrative.
