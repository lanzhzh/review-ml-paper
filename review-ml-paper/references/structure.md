# Review the argument before editing sentences

Use the tests relevant to the supplied material. The reading list in SKILL.md explains their origins. Preserve valid disciplinary alternatives.

## Establish what the reader should learn

Write the question, the strongest defensible answer without branding and the result that most constrains it. State what changes for a researcher or practitioner. If the method and proposed explanation have different levels of support, choose the title accordingly. A useful intervention can survive a failed explanation.

For each central claim, identify its locator, required evidence, observed evidence, strongest plausible competing explanation and a result that would change the verdict. Distinguish observation, intervention, theoretical prediction and conjecture. If the gap is experimental, propose a minimal control and state how each outcome changes the wording. If a missing qualifier is enough, correct it without requesting unnecessary experiments.

## Check the opening

Read the first sentence of the abstract and introduction separately. What exactly was studied? What happens, and why might it surprise the reader? When the problem is a mismatch between a metric and observed behavior, put both in the same sentence. Let the next sentence explain why the mismatch matters.

- **Scope.** Temporarily remove each modifier. If the claim now includes an untested model family, population or setting, restore it. Compare the subject with the title, experiment rows, captions and conclusion. Flag any unexplained broadening.
- **Measurement.** Move evaluator names and scoring procedures to the first metric definition when they only explain how the score was obtained. Keep the distinction in the opening if removing it changes whose score is reported, conceals a disagreement between evaluators or reverses the finding. Define the measure before readers interpret a numerical comparison.
- **Strength.** Check that the same cases support both sides of the contrast. Separate averages cannot establish that a failure occurs in high-scoring examples. Use “can” for a documented possibility. Words such as “severe” or “frequent” require evidence of magnitude or prevalence.

For example, suppose only streaming systems were tested and individual high-scoring translations omitted names. Write “Streaming translation systems can omit names even when translation scores are high.” Explain which evaluator produced the scores in the evaluation section. If the finding depends on a disagreement, keep both judgments visible. “Human reviewers found missing names in translations that the automated evaluator rated highly.”

In the edit rationale, identify the inference protected by a retained qualifier and say where any displaced detail is recovered. Verify that destination in the revised manuscript when available.

## Read the manuscript three ways

1. Read only the title, abstract and introduction. Identify the problem, who cares, why a reasonable baseline fails, what the closest work leaves unsolved, the proposed change and the result under its actual conditions. Mark the first missing link. If the abstract is a catalogue, retain one decisive comparison and a material exception. Move supporting results to named locations. For theory, a precise conditional guarantee may replace a numerical headline.
2. Read only the paragraph summaries. Assign each paragraph a job and one sentence of content. Mark repeated jobs, unsupported jumps, premature notation and switches back to a finished topic. For an important break show the old order, proposed order and what the reader will know at the transition. Join a section's last question or finding to the next section's first action. Adding “therefore” cannot repair absent evidence.
3. Read only the figures, tables and captions. Write one defensible finding per object, with comparator, population, units and uncertainty when available. Compare this sequence with the contribution list. Move a decisive control into the main text when a headline depends on a hidden result. Preserve negative cases. For a theory paper follow the chain of definitions, assumptions, lemmas, conclusion and counterexample instead. Name which step uses each nontrivial assumption and what a violation would change.

Report the most consequential mismatch with a locator and repair for each applicable reading. Avoid padding the report with generic advice when a test passes.

## Check model and evidence continuity in the abstract

1. Identify the question the opening makes the reader expect the paper to answer. Track each named model, task and dataset from its first mention to its role in the answer. A specific opening measurement creates an expectation of follow-up in that setting. If it is only a motivating example, say why it matters or move the measurement to the introduction. Never generalize a local percentage by simply removing the model name.
2. For each headline result check the exact model variant, workload, comparator, held-fixed factors, metric, denominator and source row. For a claim about one design choice prefer a comparison that holds the other components fixed. If both training and inference changed, describe the complete system comparison. Keep a cost and its quality tradeoff attached to the same baseline.
3. If the next result changes models, identify what stays the same and what new question the change answers. Name the new setting before its number. A shared method or configuration can connect a controlled test of accuracy to a deployment test of cost. Do not imply that a timing fraction measured on one workload also applies to the next. When no second result is needed, keep a single coherent comparison.
4. Read the opening and the last two sentences without the middle. Can a reader tell what was tested, on which model, relative to what, and with what limitation? Then read the entire abstract and resolve each “this”, “the model” and “the gain”. Check that the title and conclusion describe the same scope. If a compression pass drops a result, revisit the corresponding premise.

For example, an abstract that begins with a latency profile on model A and reports only accuracy on model B leaves the link unclear. State the shared problem first. Either report A's relevant outcome and explicitly motivate the move to B, or move the A-specific profile to the introduction and use B throughout the abstract. Do not invent a result to complete the sequence.

## Choose the smallest edit that repairs the logic

Repair local ambiguity at the word or clause level. If adjacent sentences repeat a point, compare incompatible populations or introduce an effect before its prerequisite, rebuild the paragraph first. Regroup paragraphs that repeatedly switch topics. Move citations, exceptions and definitions with their claims. Use a running example if it exposes why an operation is needed. Keep fictional illustrations separate from empirical results.

Check what the reader knows at each sentence opening, what deserves emphasis at the close, and whether the verb carries the action. Keep subjects near verbs when intervening detail delays the point. Repeating a precise technical term may improve continuity more than a synonym. Remove a word only if its removal preserves meaning, scope, emphasis and uncertainty.

For each rebuilt passage provide source IDs, a continuous English version and an English explanation of the change in order. Map each original unit to final output IDs or to an explained deletion, move or verification query. Give each new sentence its own reason, including why it follows the previous sentence when order changes. Reference the chosen text in the ledger so the author cannot apply both a paragraph rewrite and conflicting local suggestions.

## Give reasons that teach

Use one primary label per material change and a second only for an independent reason. Render labels in English in the report. A label alone is never an explanation.

| ID | Principle | Question the explanation should answer |
|---|---|---|
| W01 | Clarity | What might a reader misunderstand about the actor or action? |
| W02 | Conciseness | Which words delay or repeat the point without adding a condition? |
| W03 | Precision | Which word, quantity or comparator changes the interpretation? |
| W04 | Coherence | What prior idea does the new opening pick up? |
| W05 | Logical progression | Which prerequisite must precede this conclusion? |
| W06 | Information hierarchy | Why move this result ahead of another detail? |
| W07 | Motivation | Which failed simple alternative explains the design choice? |
| W08 | Specificity | What observation replaces the vague evaluation? |
| W09 | Evidence alignment | What is the strongest claim this comparison permits? |
| W10 | Consistency | Where else must the same definition or convention hold? |
| W11 | Readability | Which competing tasks did the original sentence impose on the reader? |
| W12 | Intellectual honesty | Which limitation, cost or contrary result changes the reader's decision? |

Identify the exact source cue, likely inference, change and benefit or evidence. Distinguish corrections required for truth or reproducibility from structural recommendations and optional stylistic preferences. Correctness and transparency take precedence over brevity. End the highest-priority issue with a transferable lesson and a concrete acceptance check.

## Worked transition (fictional)

S1 reads “We cache the prompt.” S2 reads “Our method is faster.” S3 reads “The same prompt is processed on every turn.” No timings were supplied.

P1 reads “The baseline processes the same prompt on every turn.” Move S3 first to establish the repeated operation that motivates the change (W07).

P2 reads “We cache that prompt for reuse across turns.” Place S1 after P1. The phrase “that prompt” links the operation to the identified redundancy (W04).

Hold S2 for verification (W09). Reducing repeated work may leave total latency unchanged if cache management is expensive. Ask for matched end-to-end timings at fixed turn count and output length. Without a timing record publish P1 and P2 alone. This example illustrates source mapping. In a live report explain the moves in the requested language.
