# Reading public reviews as an author

Start with the [two ICLR examples](https://www.iclr.cc/Conferences/2022/ReviewerGuide) near the end of the guide. The conference selected an acceptance recommendation and a rejection recommendation for their quality. In the first, trace how a positive review can still suggest a specific component check. In the second, identify the closest method, the precise change and the simpler setting that could test the explanation. Try writing the strongest contribution that survives the criticism.

Read the [ICLR guide](https://iclr.cc/Conferences/2025/ReviewerGuide), [ICLR feedback guidance](https://blog.iclr.cc/2024/10/09/iclr2025-assisting-reviewers/), [ICML tutorial](https://icml.cc/Conferences/2022/ReviewerTutorial) and [NeurIPS guidelines](https://neurips.cc/Conferences/2026/ReviewerGuidelines) for context. These are historical sources for editorial practice. Verify current venue requirements separately.

## Cases to practice on

Each row below is an editorial exercise inspired by an individual objection. The public discussion links identify the submission. A reviewer’s concern is a question to investigate, not an established flaw in the final paper.

| Case | Exercise for the author |
|---|---|
| [Generating programming puzzles](https://openreview.net/forum?id=hqUznsPMLn) | Imagine superficial edits that change a diversity score without changing the underlying puzzle. What can be checked by rescoring the existing examples? |
| [Dynamic assortment selection and pricing](https://openreview.net/forum?id=J7hbPeOZ39) | Underline every use of an exact optimum in the argument. Which ones are estimates in the algorithm? Identify the bound that would connect them. |
| [Dense vision with diffusion models](https://openreview.net/forum?id=az5WtGe48n) | An added objective can change the size of each update. Design a control that separates scale from information. |
| [DarkBench](https://openreview.net/forum?id=odjMSBSWRt) | Show how stable totals can coexist with disagreement on individual examples. Decide which form of agreement the proposed use requires. |
| [Soft weight rescaling](https://openreview.net/forum?id=DnBjhWLVU1) | Retain the distinguishing operation in the introduction. Move technical comparisons to related work and remove a repeated paragraph. Explain what the reader knows at the new transition. |
| [Linear-time sequence modeling](https://openreview.net/forum?id=dM1wO2OkbO) | Treat the distinction from a predecessor and the coherence of the research question as separate concerns. Can one be resolved while the other remains? |

## Follow a discussion through the decision

Read each review first and write down the one fact that would change your mind. Then compare the reply and area chair’s assessment. Locate the evidence that actually appeared. These cases illustrate different outcomes for individual objections even when a paper was accepted.

- **Generative models.** Compare the [reviews](https://papers.nips.cc/paper/2020/file/92c3b916311a5517d9290576e3ea37ad-Review.html), [reply](https://papers.nips.cc/paper_files/paper/2020/file/92c3b916311a5517d9290576e3ea37ad-AuthorFeedback.pdf) and [meta-review](https://papers.nips.cc/paper_files/paper/2020/file/92c3b916311a5517d9290576e3ea37ad-MetaReview.html). List the sample counts behind compared ratings. Separately check what the added denoising analysis explains and what still needs attribution to prior work.
- **Parameter sharing.** Compare the [reviews](https://papers.nips.cc/paper_files/paper/2020/file/42cd63cb189c30ed03e42ce2c069566c-Review.html), [reply](https://papers.nips.cc/paper_files/paper/2020/file/42cd63cb189c30ed03e42ce2c069566c-AuthorFeedback.pdf) and [meta-review](https://papers.nips.cc/paper_files/paper/2020/file/42cd63cb189c30ed03e42ce2c069566c-MetaReview.html). Identify the analytical contribution that survives mixed performance. Separate the request for a direct baseline from the request for a clearer explanation.
- **Visual robustness.** Compare the [reviews](https://papers.nips.cc/paper/2020/file/98b17f068d5d9b7668e19fb8ae470841-Review.html), [reply](https://papers.nips.cc/paper_files/paper/2020/file/98b17f068d5d9b7668e19fb8ae470841-AuthorFeedback.pdf) and [meta-review](https://papers.nips.cc/paper_files/paper/2020/file/98b17f068d5d9b7668e19fb8ae470841-MetaReview.html). Sort the controls into ones already present, ones newly performed and questions about the mechanism that remain open. Which results belong in the main text?

## How the cases were selected

For v0.4 we screened the weakness, question and combined strength/weakness fields in the [public ICLR review archive](https://huggingface.co/datasets/MlouisBE/iclr-rebuttal-analysis/tree/4af715e4725ecd57cc95684b465114958b83f625/data/processed/parquet). The 2024 and 2025 tables contained 28,028 and 46,748 review rows respectively. These are counts of records screened by software, including withdrawn submissions. Screening counted at most one match per row per pattern. The whole-word pattern for “baseline” or “baselines” matched 6,451 and 11,477 rows. A match may be praise, a criticism or a passing reference. Frequency was used to find examples, never to rank the importance of a problem.

We inspected 92 selected passages from 85 distinct forum IDs, excluding withdrawn papers from this closer reading. Selection favored actionable requests, specific manuscript locations and reviewer updates. We also examined longer passages from ten of these cases. The review text came from the archive. The discussion-thread field was empty for both years, so a reviewer’s update is not treated as the original author reply. The three complete review–response–meta-review comparisons above come from the NeurIPS proceedings.

The sample is purposive. It does not identify award-winning individuals, represent the full population of reviewers or establish what causes acceptance. Only the ICLR guide examples are described here as officially selected. The exercises are our own synthesis. The skill needs no network access to run these checks on a supplied draft.
