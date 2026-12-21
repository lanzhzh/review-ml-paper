# What does the comparison establish?

For each consequential result, find the comparison that would change the recommendation. Put the answer next to the affected claim in the existing review. Skip checks unrelated to that claim.

## Separate the questions before rewriting

| Claim | Check | Defensible wording if the check fails |
|---|---|---|
| A signal initiates a failure | Separate onset from persistence. Compare early and late interventions of matched strength. Estimate the signal on separate data. Check whether it predicts the next change beyond current severity and time. | Report the observed association or ability to control the failure. Leave its origin open. |
| A learned allocation improves performance | Fix total resources. Compare against a feasible neutral allocation as well as an intentionally adverse one. Test placement at fixed count separately from changing counts. | Identify which intervention hurts. Leave the advantage over the neutral policy unresolved. |
| A component causes the gain | Track the checkpoint, training data, tuning budget and other components. Separate a frozen perturbation from a retrained baseline. | Attribute the observed contrast to the complete systems if several factors changed. |
| An auxiliary objective improves the task | Trace the intermediate score and final endpoint on the same cohort. Inspect every backbone for a reversal. | State the intermediate gain alongside any downstream loss, including adverse evidence found only in an appendix. |
| A system is more efficient | Rebuild resource totals and quality for each comparator. Separate stage timing, full latency, throughput and cost per success. Test the reported workload mixture against other measured mixtures. | Limit the claim to the measured resource, workload and comparator. State the quality cost. |

## Reconstruct the headline

1. Find the original counts, units, eligibility rules, run IDs and source precision. Label a value as reported, independently recomputed or estimated from rounded inputs. If a count conflicts with a percentage, preserve both in the review and omit the disputed assertion from the clean draft until verified.
2. For paired inputs, write the event and denominator for each percentage. A final preference and a reversal of an earlier preference are distinct. Check how ties and missing pairs enter both counts. Never infer a pair frequency from group means.
3. For each run, divide total resource use across all attempts by the number of successes. A run with zero successes has no finite cost per success. Distinguish the mean of run-level ratios from the ratio of pooled totals. Keep the original aggregation visible.
4. Show which examples or seeds selected the setting, which evaluated it and which appear in both. State what the uncertainty interval covers. One training run with many resampled test examples cannot measure variation across training runs.
5. Read the title, abstract, main table, figure caption and conclusion together. For every highlighted gain, locate the matching adverse control, change in denominator or reversal. Put a qualification where it first changes the interpretation. A score from one cohort cannot be paired with a timing estimate from another without explicit labeling.

## Worked review with fictional data

A draft claims “Our scheduler halves delivery time without reducing reliability.” On 100 requests, the baseline spends 900 seconds and delivers 90 results. The scheduler spends 450 seconds and delivers 75. A separate run on the 60 requests both completed reports only processing time.

**Replacement.** “Across 100 requests, the scheduler reduced total processing time from 900 to 450 seconds. It delivered 75 results compared with 90 for the baseline. Processing time per delivered result fell from 10 to 6 seconds.”

**Why.** The first sentence names the measured quantity and workload. The second preserves the 15-point drop in completion rate. The third includes the cost of failures. The reduction per result is 40%. The selected subset cannot establish end-to-end latency on the full workload.

**Completion test.** Verify that both totals include failed attempts and use the same timing boundaries. If only successful requests were timed, withdraw the failure-inclusive estimate. To support unchanged reliability, specify a justified margin and evaluate uncertainty against it.

## Final handoff

When separate packages are requested, build each from an explicit list of files for one manuscript. Exclude other drafts, personal paths, restricted identifiers and internal notes. Check the source excerpts, image labels and exported metadata as well as the rewritten prose. Extract each archive into a fresh directory and verify that local links, images, editable assets and ledger IDs resolve. State which checks ran and which evidence remains unavailable. Keep recipient details outside the public skill.
