# Turn a reviewer objection into a revision

Use this pass before finalizing a full review, and when checking a response or revised manuscript. Apply only the relevant test for a narrow request. Put the result in the existing memo and edit ledger. Keep simulated objections distinct from feedback supplied by a real reviewer.

## Identify the contribution worth protecting

Describe the question, the closest credible alternative and what a reader learns even if the strongest explanation fails. Point to the exact result worth retaining. Explain why it matters for a named reader or decision. A careful negative result, useful diagnostic or narrower theorem can matter even without the highest score.

Read only the title, the first paragraph, contribution statements and the first and last sentences of each results section. Write one scientific question that connects them. If two results answer unrelated questions, either show which inference connects them or make one a secondary result. Give the actual replacement transition. Delete a repeated contribution list only after checking that no evidence, scope restriction or citation disappears with it.

## Check the objection against the manuscript

Before saying “missing,” search the supplied version for synonyms, model aliases, alternative notation and the relevant baseline. Inspect tables, notes, captions, appendix proofs and authorized supplements. Compare the exact population, training conditions and measurement. If material is inaccessible, name the unavailable source and restrict the finding to what you could inspect.

| Finding | Revision and stopping condition |
|---|---|
| The same evidence already answers the question at the point of use | Withdraw the objection. Preserve the passage if its precision is a strength. |
| The answer is correct but difficult to find | Move the decisive number or premise into the main argument and link the detail. Stop once a first-time reader can recover the reasoning. |
| A related result answers a different question | Name the changed factor. Preserve what the result supports. Ask only for the missing contrast if the stronger claim matters. |
| The evidence is absent or contradictory | Give a defensible sentence for the current draft. Identify the cheapest record, analysis or experiment that could restore the stronger wording. |

A hidden answer can be a presentation problem. A reviewer overlooking it is evidence of possible ambiguity, never proof that an experiment is missing.

## Choose one decisive challenge

Use the challenge most likely to change the recommendation. Avoid a list of every possible additional experiment.

- **Originality.** Identify the nearest verified predecessor. Compare its inputs, operation, supervision and test conditions with this method. Try to express the new method using the predecessor’s notation. If they coincide under a restriction, state the restriction and what survives outside it. Supply a precise related-work sentence. Without a checked source, label novelty unresolved.
- **Metric validity.** Construct a minimal example in which the reported metric improves while the intended capability stays fixed or deteriorates. Identify the shortcut that makes it possible. Test it against existing samples before proposing new data. Label hypothetical examples as such. Distinguish agreement on individual items from agreement on average scores.
- **Attribution.** Ask what else changed with the proposed component. For an auxiliary loss, inspect gradient or update magnitudes and the tuning budget. For a new judge, hold the candidate responses fixed. For an inference method, match sampling effort and stopping conditions. Specify which rival explanation each control would eliminate.
- **Theory.** Trace the object in the theorem to the operation executed by the algorithm. Check where a population quantity becomes an estimate, an exact optimizer becomes an approximation, or a frozen condition starts varying. Identify the first unsupported proof step. Give a restricted statement or a small counterexample if justified.
- **Scope.** Select a realistic input or subgroup for which the result could reverse. Prefer an existing negative case. A request for more benchmarks needs a named failure mode that the current tests cannot detect.

## Write the feedback a student can act on

Lead with the most consequential unresolved question. For each major issue, connect the following in a short paragraph or a compact table.

1. Quote the disputed clause with a locator and identify the strongest supporting exhibit.
2. Explain the exact inference a skeptical reader could challenge. Separate observed facts from a possible explanation.
3. Give one paste-ready revision and explain why each changed clause is warranted.
4. Give the smallest next check, the result that would change the recommendation, and a stopping point. If the existing evidence settles the issue, give the move or edit alone.
5. Link the affected title, abstract, figure, result and conclusion by ledger ID where relevant. Make one repair cover repeated symptoms.

Keep a worthwhile extension separate from a submission blocker. A costly new experiment is warranted only if it distinguishes plausible answers to the central question and the author wants to keep that claim. State what the paper can still contribute without it. Never predict acceptance or manufacture a reviewer score.

## Reassess after a reply

Track the objection, what the response actually supplied, what is visible in the revised paper and what remains open. Distinguish a clarification, a newly reported result, a proposed future test and an unsupported assertion. A promised experiment remains pending. A revised sentence can close a wording objection while the original scientific question remains open.

When reviewers disagree, identify the premise on which their recommendations diverge. If one accepts a measurement and another disputes the mechanism, address the two judgments independently. Give credit for a resolved objection and remove it from the active list. A changed rating alone cannot close an issue. Do not infer that a particular response caused a decision.

## Worked revision with fictional data

**Draft, abstract A2.** “Our judge reliably identifies which answer humans prefer.” Section 4 reports identical mean scores for the judge and human panel. Appendix Table B2 reports 61 agreements on 100 forced-choice pairs without ties.

**Check.** The paper already measures agreement. Two judges can each prefer answer A on half the pairs yet disagree on every pair. Matching marginal frequencies alone cannot establish agreement. The table answers the relevant question more directly than the headline.

**Replacement A2.** “The judge agreed with the human panel on 61 of 100 answer pairs (Table B2).”

**Why.** Name the decision unit, bring the denominator forward and remove the undefined reliability claim. Calling the pairs held out would require a documented split. No new annotation is needed to report observed agreement. If the paper advocates replacing human raters, compare against human-to-human agreement under the same protocol and examine which disagreements matter for the intended use.

**After a response.** If the authors point to B2 but leave A2 unchanged, acknowledge the existing measurement and keep the placement issue open. Once the revised abstract reports 61 of 100, close the wording issue. A proposal to study replacement later adds no evidence for deployment.
