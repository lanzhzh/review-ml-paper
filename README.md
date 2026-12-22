# ML Paper Review

[Download v0.4](https://raw.githubusercontent.com/lanzhzh/review-ml-paper/v0.4/downloads/releases/review-ml-paper-v0.4.zip) or [keep a copy of v0](https://raw.githubusercontent.com/lanzhzh/review-ml-paper/v0/downloads/releases/review-ml-paper-v0.zip). Extract it. Move the complete review-ml-paper folder into ~/.agents/skills/ for your user account or .agents/skills/ in a repository for a project installation. Choose one location. Keep the agents and references folders beside SKILL.md. See [OpenAI's skills guide](https://learn.chatgpt.com/docs/build-skills).

Start a new Codex session. Type $review-ml-paper and select the skill. If it does not appear, check for an extra nested folder, then restart Codex. A quick test with invented data follows.

> Use $review-ml-paper on this fictional sentence only. “Our system is twice as fast with unchanged quality.” At batch size one, decode time fell from 60 to 30 ms per token. Accuracy fell from 89% to 87% on 100 items. Give an English replacement and explain the evidence limits.

Expect a distinction between token time and full-request latency and a two-percentage-point accuracy loss.

## Review your paper

Attach the authoritative manuscript in an environment approved for the work. Include relevant source tables, previous reviews and publication restrictions. Do not upload private drafts to the download website.

> Use $review-ml-paper for a full English review of this draft. Read from the title through the appendices. Repair gaps a first-time reader would encounter. Check methods, figures, tables, references and conclusions against the evidence. Produce the offline HTML reading copy and a CSV of edits and reasons. Keep unresolved questions separate.

## Try the offline review template

The optional [offline template](review-ml-paper/references/offline-review.md) builds a reading copy and CSV ledger from the same review. Open the HTML in a browser to compare passages, accept or reject suggestions, leave comments and return feedback. The original manuscript stays untouched.

From a checkout containing the template, try the [fictional example](examples/review.json) with Python 3.10+.

    python3 review-ml-paper/scripts/render_review.py examples/review.json demo
    python3 -m unittest discover -s tests

Open `demo/review.html` directly. The renderer uses the Python standard library. The optional browser check, `python3 tests/check_browser.py`, requires Playwright for Python and its Chromium browser. The existing v0.4 download predates the template.

## Practice with public reviews

Read the [case studies and source notes](review-ml-paper/references/review-cases.md). Then try the [reviewer exercises](review-ml-paper/references/reviewer.md) on your own draft.

> Use $review-ml-paper to challenge my main claim. Check whether the paper already answers the objection, including in the supplement. Show the smallest defensible text change. Recommend an experiment only if its result would change the conclusion.

## Review a revision

> Use $review-ml-paper to compare this revision with the attached ledger. Verify each change against the actual text and graphics. Explain remaining gaps and any new overclaim.

Read proposed edits before applying them. Original authors remain responsible for claims, disclosures and final wording.

## Update or roll back

Return to this repository. Compare its version with the heading in SKILL.md. Back up any customized folder outside the skills directory. Replace the whole folder with the downloaded one and start a new session. For a previous version use its dated or versioned download. Updates are manual.

## What the skill checks

The [supervision guide](review-ml-paper/references/supervision.md) adapts ideas from [HKUSTDial Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills), © 2026 Yuyu Luo (methodology) and contributors. The adapted guide is distributed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See its attribution for changes and source links. It works offline without installing additional skills.

- [First-time reader test](review-ml-paper/references/reader.md) with a fictional example
- [Argument and section structure](review-ml-paper/references/structure.md)
- [Whole-paper continuity](review-ml-paper/references/continuity.md)
- [Comparison checks and a worked example](review-ml-paper/references/comparisons.md)
- [Scientific evidence](review-ml-paper/references/audit.md)
- [Sentence-level editing](review-ml-paper/references/editing.md)
- [Figures, tables and captions](review-ml-paper/references/visuals.md)

## Track updates with Git

If you prefer Git, clone this repository outside the skills directory. Copy the inner `review-ml-paper` folder to your chosen skills location. To update, run `git pull --ff-only` in the clone and replace the installed copy. The main branch tracks the current release. The `v0` tag pins the original package.

## Release history

**[v0.4](https://raw.githubusercontent.com/lanzhzh/review-ml-paper/v0.4/downloads/releases/review-ml-paper-v0.4.zip)** adds a reviewer perspective, a check for answers already in the manuscript, practical exercises from public reviews and a separate assessment of what each author reply resolves.

**[v0.3](https://raw.githubusercontent.com/lanzhzh/review-ml-paper/v0.3/downloads/releases/review-ml-paper-v0.3.zip)** separates evidence for control, mechanism and efficiency. It adds neutral baselines, checks for adverse results across models, and a worked example of cost per successful result. It also covers separate offline review packages.

**[v0.2](https://raw.githubusercontent.com/lanzhzh/review-ml-paper/v0.2/downloads/releases/review-ml-paper-v0.2.zip)** adds claim-specific checks, a trace of one case across figures and prose, and prioritized student actions with completion tests.

**[v0.1](https://raw.githubusercontent.com/lanzhzh/review-ml-paper/v0.1/downloads/releases/review-ml-paper-v0.1.zip)** adds an [opening check](review-ml-paper/references/structure.md#check-the-opening) for model scope, measurement details and evidence behind surprising contrasts.

**v0** introduces the English review workflow, a student reading list, a complete manuscript review, an illustrated reading copy and a revision audit. The package contains only Markdown and YAML. The downloads are for installation. To inspect the skill first, open [SKILL.md](review-ml-paper/SKILL.md).

[Latest version and SHA-256](downloads/latest.json)
