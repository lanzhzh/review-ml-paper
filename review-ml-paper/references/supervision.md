# Decide what the student should fix first

Use this guide for a full review or a submission decision. For a narrow edit, use only the check that could change that edit. Put findings in the existing memo and link to the sentence ledger by ID. Keep the reading copy clean.

## Choose the test from the claim

Read the title and abstract before looking at section names. Complete this sentence privately for each central claim. “A reader could reject this claim if ___.” Choose the corresponding test below. A mixed paper may need several tests. A target venue may change the required format. Verify any binding rule against the current official instructions before calling a submission noncompliant.

| What the reader is asked to believe | First check | What survives a failed check? |
|---|---|---|
| A component explains a gain | Hold the training budget and other components fixed. Look for a matched comparison that isolates the component. | Report a system comparison if valid. Leave the cause open. |
| A system saves resources | Reconstruct the cost of completing the same workload under the same quality constraint. Include unsuccessful attempts. | Name the measured resource and report the quality change beside it. |
| A benchmark measures a capability | Trace an item from selection through labeling to scoring. Check split overlap, ambiguous labels and whether a shortcut earns credit. Inspect the most affected slice. | Limit interpretation to performance on the scored items until the capability is validated. |
| A theorem explains an observation | Match assumptions to the measured setting. Identify the observable predicted by the conclusion and a case that separates it from a rival account. | Preserve the conditional theorem. Describe its empirical relevance as provisional. |
| A human study supports a population claim | Match recruitment, assignment, repeated observations, exclusions and analysis units. Check what the outcome instrument measures. | Bound the claim to the observed sample and outcome when justified. |

## Follow one case across the paper

When a concrete failure motivates the paper, locate one documented case. Record its source ID, input, observed failure, changed operation and outcome. Follow it through the introduction, figure, method and results wherever it appears. Identify the first point where a reader could mistake a new input, run or model for the original. Label the switch or restore the matched case. If the paper has only aggregate evidence, retain the aggregate claim and request a paired record only when the argument depends on it. A teaching example must never become experimental evidence.

Give each figure a question. For a failure example, show the relevant input and mark the exact error. For a mechanism, trace one item through the changed operation. For a comparison, identify the comparator, units and uncertainty. Cover the surrounding prose and answer the question from the rendered figure and caption. If a panel cannot answer it, specify what to move, label or remove and retest at publication size. Record any missing source data separately.

## Rank repairs and verify them

Open the decision memo with the issue most likely to change the paper's conclusion. Group repeated symptoms under one cause. Link every affected passage and figure. Preserve complete line edits below the memo.

- **Claim at risk.** An unsupported inference changes the central result. Give a defensible replacement now and the smallest check that would justify a stronger statement.
- **Interpretation at risk.** The evidence exists, but readers can infer the wrong comparison or cannot reproduce it. Repair the earliest misleading passage and check downstream uses.
- **Local edit.** Meaning is stable. Explain the reading benefit in the ledger. Keep personal style preferences out of the submission decision.

Separate what the manuscript shows, what you independently recomputed and what still requires a source record. For each major repair, specify a student action and a visible completion test. On resubmission, inspect the changed evidence before closing the issue. A narrower sentence can resolve an overclaim while leaving the proposed mechanism untested.

## Worked decision with fictional data

Abstract, sentence 2 claims that a new decoder “halves latency without affecting accuracy.” Table 2 reports 60 and 30 ms per generated token, with 89 and 87 correct predictions on the same 100 items. Figure 1 labels the ratio “2× faster requests.”

**Claim at risk.** Replace the abstract sentence with “The decoder reduced time per generated token from 60 to 30 ms. Accuracy fell from 89% to 87% on the same 100 items.” The first sentence limits the timing claim to the measured operation. The second gives the observed difference without asserting a population effect.

**Student action.** Relabel Figure 1 “Time per generated token (ms)” and show both times. Check the title and conclusion for the same extrapolation. Close the wording issue when all four locations agree with Table 2. Restoring the broader claim would require matched end-to-end timings and evidence of accuracy equivalence under a justified margin. A new caption alone cannot supply either result.

## Attribution

This guide adapts review ideas from [HKUSTDial Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills), © 2026 Yuyu Luo (methodology) and contributors. See [pre-submission review](https://github.com/HKUSTDial/Supervisor-Skills/tree/main/skills/pre-submission-reviewer), [introduction drafting](https://github.com/HKUSTDial/Supervisor-Skills/tree/main/skills/intro-drafter), [benchmark design](https://github.com/HKUSTDial/Supervisor-Skills/tree/main/skills/benchmark-paper-template) and [figure design](https://github.com/HKUSTDial/Supervisor-Skills/tree/main/skills/figure-designer). We reorganized the guidance around ML claims, added fallback decisions, linked revision checks to the ledger and wrote a fictional example. This guide is shared under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), the [upstream license](https://github.com/HKUSTDial/Supervisor-Skills/blob/main/LICENSE).
