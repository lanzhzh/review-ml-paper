# Offline review template

Use this optional renderer after reading the authoritative manuscript, checking the evidence and writing the review. It formats your work. It cannot extract a PDF, judge a claim, check completeness or apply changes to the author's files. The source PDF remains authoritative for page order, equations, visuals and exact wording.

## Build the handoff

Run from the installed skill directory with Python 3.10 or later. The renderer uses only the standard library. Point it to a private UTF-8 file you prepared and a new output directory.

    python3 scripts/render_review.py /path/to/review.json /path/to/handoff

Give the author both files from that directory. Keep the JSON input and any working assets private. No server or network is needed to build or open the review.

- **review.html** contains the memo, section notes, revised reading copy, visuals and original wording linked to reasons. Without JavaScript, clicking a passage jumps to the edit ledger and back.
- **ledger.csv** contains the reviewer’s recommendations in reading order. Import every column as text in a spreadsheet. Source quotations may start with formula characters. The file preserves the original text.

## Write the input

This fictional excerpt shows the shape of a review. A full review includes the complete reading copy and the checks requested in the skill. Label missing material and partial coverage in the memo.

    {
      "source": "Draft 2 · excerpt from page 1",
      "memo": "Limit the speed claim to the measured operation.",
      "sections": [{
        "heading": "Title and abstract",
        "feedback": "The measurements exclude the time to load the index.",
        "units": [
          {"id": "T1", "page": "1", "type": "title", "decision": "retain",
           "original": "Measuring Search Latency",
           "rationale": "Names the operation without promising an end-to-end improvement."},
          {"id": "S1", "page": "1", "type": "sentence", "decision": "revise",
           "original": "Our service runs twice as fast.",
           "replacement": "Median search latency fell from 18 to 9 ms.",
           "rationale": "Table 1 times the search step only."}
        ]
      }]
    }

Use these conventions to keep the HTML and ledger aligned.

- Give each section a heading, feedback and a nonempty list of units in reading order. The first heading labels the opening in the outline. Its first unit is the paper title. Later headings appear above their sections. Use separate sections for references, appendices and other distinct material.
- Each unit has a unique stable ID (letters, digits, underscores or hyphens), page as text, type, decision and rationale. Record exact source wording in `original` or label a normalized transcription in the rationale. Use `"join": true` to continue the preceding sentence's paragraph. Keep an existing ID when revisiting the same issue.
- Use `revise`, `split` or `merge` with both `original` and `replacement`. Keep each split or merge together as one reviewable group and explain the mapping. Link moved material through IDs in the two rationales for deletion and insertion. Use `add` with only `replacement`, `delete` with only `original`, and `retain` or `verify` with only `original`. Give retained text a reason. Put an unresolved question and evidence locator in the verification rationale. Count such queries separately from edits.
- All prose is plain text. Attach a figure, complex equation or table to a caption unit with `"image": "figures/result.png"` and `alt` text. Use only authorized local PNG or JPEG files inside the input directory. Inspect crops, metadata and identifiers before rendering. A small table can instead use `"table": [["Method", "Time (ms)"], ["Baseline", "18"]]`. The first row holds headers. A caption change leaves the artwork intact. If changing the artwork itself, provide a separate labeled comparison. Use a custom layout for material the template cannot faithfully represent.

## Review and return

Open the file offline, check the first and last passage on every page against the ledger, read the proposed text without markup, and verify images and captions. Check that quoted text and names are permitted for all recipients.

Select **Highlight edits** to reveal changes, deletion markers and author queries. Click a passage to compare wording in the side panel. Use **Browse edits** to filter changes and find a passage by ID, wording or reason. Left and right move between entries. A accepts, R rejects, U resets the decision, C opens a comment and Esc exits. Retained passages and queries take comments only.

Pending changes preview the proposed text. Rejection shows the original. The reader stores decisions locally when browser storage is available. Choose **Review** to export a JSON file or save a self-contained HTML copy. Export before closing or moving the file, especially when storage is blocked. JSON contains excerpts and reviewer details. The saved HTML includes the entire review. Treat both as private.

Import feedback into the exact same edition. Merge preserves comments and returns conflicting decisions to pending. Replace discards local feedback after confirmation. Check the decisions against the actual revision before closing issues. A decision in the reader changes the preview only.
