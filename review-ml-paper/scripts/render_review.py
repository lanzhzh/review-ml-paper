"""Build an offline reading copy and CSV ledger from a single review."""

import argparse
import base64
import csv
import difflib
import hashlib
import json
import re
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
FIELDS = (
    "id",
    "section",
    "page",
    "type",
    "original",
    "decision",
    "replacement",
    "rationale",
)
CHANGES = {"revise", "add", "delete", "merge", "split"}


def text(record, key):
    value = record.get(key)
    if not isinstance(value, str) or not value.strip() or "\x00" in value:
        raise ValueError(f"Expected nonempty text for {key}")
    return value


def fields(record, allowed):
    if not isinstance(record, dict) or record.keys() - allowed:
        raise ValueError(f"Expected an object with fields from {sorted(allowed)}")


def check_unit(unit, first, previous):
    fields(unit, (set(FIELDS) - {"section"}) | {"join", "image", "alt", "table"})
    key = text(unit, "id")
    if not re.fullmatch("[A-Za-z0-9][A-Za-z0-9_-]*", key):
        raise ValueError(f"Invalid ID: {key}")
    for name in ("type", "page", "rationale"):
        text(unit, name)
    decision = text(unit, "decision")
    if decision not in CHANGES | {"retain", "verify"}:
        raise ValueError(f"Unknown decision for {key}")
    if decision != "add":
        text(unit, "original")
    elif unit.get("original", "") != "":
        raise ValueError(f"An addition has no original: {key}")
    if decision in CHANGES - {"delete"}:
        if text(unit, "replacement") == unit.get("original"):
            raise ValueError(f"Unchanged replacement for {key}")
    elif unit.get("replacement", "") != "":
        raise ValueError(f"Unexpected replacement for {key}")
    if (unit["type"] == "title") != first or first and decision in {"add", "delete"}:
        raise ValueError("Start with exactly one title")
    if "image" in unit or "alt" in unit:
        text(unit, "image")
        text(unit, "alt")
        if "table" in unit:
            raise ValueError(f"Choose one visual for {key}")
    if "table" in unit:
        table = unit["table"]
        if (
            not isinstance(table, list)
            or len(table) < 2
            or any(
                not isinstance(r, list)
                or not r
                or len(r) != len(table[0])
                or not all(isinstance(c, str) for c in r)
                for r in table
            )
        ):
            raise ValueError(
                f"Expected a rectangular table including headers for {key}"
            )
    if ("image" in unit or "table" in unit) and (
        first or decision in {"add", "delete"}
    ):
        raise ValueError(f"Attach existing artwork to its caption: {key}")
    if (
        not isinstance(unit.get("join", False), bool)
        or unit.get("join")
        and (
            not previous
            or any(
                u["type"] != "sentence" or "image" in u or "table" in u
                for u in (previous, unit)
            )
        )
    ):
        raise ValueError(f"Only adjacent sentences may share a paragraph: {key}")


def rows(review):
    fields(review, {"source", "memo", "sections"})
    text(review, "source")
    text(review, "memo")
    sections = review.get("sections")
    if not isinstance(sections, list) or not sections:
        raise ValueError("Expected at least one section")
    seen = set()
    for section in sections:
        fields(section, {"heading", "feedback", "units"})
        heading = text(section, "heading")
        text(section, "feedback")
        units = section.get("units")
        if not isinstance(units, list) or not units:
            raise ValueError(f"Empty section: {heading}")
        previous = None
        for unit in units:
            check_unit(unit, not seen, previous)
            if unit["id"] in seen:
                raise ValueError(f"Duplicate ID: {unit['id']}")
            seen.add(unit["id"])
            previous = unit
            yield {**unit, "section": heading}


def artwork(unit, root):
    if "image" in unit:
        path = (root / unit["image"]).resolve()
        if (
            Path(unit["image"]).is_absolute()
            or not path.is_relative_to(root)
            or not path.is_file()
        ):
            raise ValueError("Images must be files inside the review directory")
        raw = path.read_bytes()
        if raw.startswith(b"\x89PNG\r\n\x1a\n"):
            kind = "png"
        elif raw.startswith(b"\xff\xd8\xff"):
            kind = "jpeg"
        else:
            raise ValueError("Only PNG and JPEG images are supported")
        data = base64.b64encode(raw).decode("ascii")
        return (
            f'<img alt="{escape(unit["alt"])}" src="data:image/{kind};base64,{data}">'
        )
    parts = ["<table>"]
    for i, row in enumerate(unit["table"]):
        tag = "td" if i else "th"
        cells = "".join(f"<{tag}>{escape(cell)}</{tag}>" for cell in row)
        parts.append(f"<tr>{cells}</tr>")
    return "".join(parts) + "</table>"


def passage(unit, root):
    key = unit["id"]
    proposed = (
        unit.get("replacement", "") if unit["decision"] in CHANGES else unit["original"]
    )
    attrs = f'id="read-{key}" href="#edit-{key}" class="unit"'
    link = f"<a {attrs}><span>{escape(proposed)}</span><small>{unit['decision']} · {key}</small></a>"
    if "table" in unit or "image" in unit:
        return f'<figure><div class="art">{artwork(unit, root)}</div><figcaption>{link}</figcaption></figure>'
    if unit["type"] == "title":
        return f"<h1>{link}</h1>"
    return link


def diff(before, after):
    def words(s):
        return re.findall(r"\s+|\w+|[^\s\w]", s)

    left, right = words(before), words(after)
    old, new = [], []
    for op, a, b, c, d in difflib.SequenceMatcher(
        None, left, right, autojunk=False
    ).get_opcodes():
        removed = escape("".join(left[a:b]))
        added = escape("".join(right[c:d]))
        if removed:
            old.append(removed if op == "equal" else f"<del>{removed}</del>")
        if added:
            new.append(added if op == "equal" else f"<ins>{added}</ins>")
    return "".join(old), "".join(new)


def detail(unit):
    key, decision = unit["id"], unit["decision"]
    original = unit.get("original", "")
    replacement = unit.get("replacement", "")
    old, new = (
        diff(original, replacement) if decision in CHANGES else (escape(original), "")
    )
    location = f"{escape(unit['section'])} · p. {escape(unit['page'])} · {escape(unit['type'])}"
    return (
        f'<section id="edit-{key}" data-key="{key}" data-choice="{decision}">'
        f'<h3>{key} · {decision}</h3><p class="location">{location}</p>'
        + (f'<h4>Original</h4><p class="original">{old}</p>' if old else "")
        + (f'<h4>Proposed</h4><p class="proposed">{new}</p>' if new else "")
        + f"<h4>{'Check' if decision == 'verify' else 'Reason'}</h4><p>{escape(unit['rationale'])}</p>"
        + f'<a class="back" href="#read-{key}">Back to passage</a></section>'
    )


def reading_copy(review, root):
    article, feedback, outline = [], [], []
    for n, section in enumerate(review["sections"]):
        heading = escape(section["heading"])
        outline.append(f'<option value="part-{n}">{heading}</option>')
        feedback.append(
            f'<h3><a href="#part-{n}">{heading}</a></h3><p>{escape(section["feedback"])}</p>'
        )
        article.append(f'<section id="part-{n}">')
        if n:
            article.append(f"<h2>{heading}</h2>")
        for unit in section["units"]:
            fragment = passage(unit, root)
            if unit.get("join"):
                article[-1] = article[-1].removesuffix("</p>") + " " + fragment + "</p>"
            elif fragment.startswith("<a "):
                article.append(f"<p>{fragment}</p>")
            else:
                article.append(fragment)
        article.append("</section>")
    return {
        "article": "\n".join(article),
        "feedback": "".join(feedback),
        "outline": "".join(outline),
    }


def asset(name):
    return (ASSETS / name).read_text(encoding="utf-8")


def render(review, units, root):
    parts = reading_copy(review, root)
    script = asset("state.js") + "\n" + asset("review.js")
    digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
    identity = json.dumps([review, parts["article"]], sort_keys=True).encode()
    parts.update(
        source=escape(review["source"]),
        memo=escape(review["memo"]),
        ledger="\n".join(detail(u) for u in units),
        fingerprint=hashlib.sha256(identity).hexdigest(),
        script=script,
        digest=digest,
        css=asset("review.css"),
        title=escape(units[0].get("replacement") or units[0]["original"]),
    )
    return re.sub(r"{{(\w+)}}", lambda m: parts[m[1]], asset("review.html"))


def build(path, output):
    review = json.loads(path.read_text(encoding="utf-8"))
    units = list(rows(review))
    result = render(review, units, path.resolve().parent)
    output.mkdir(parents=True, exist_ok=False)
    (output / "review.html").write_text(result, encoding="utf-8", newline="\n")
    with (output / "ledger.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(units)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path)
    parser.add_argument(
        "output", type=Path, help="New directory for review.html and ledger.csv"
    )
    args = parser.parse_args()
    try:
        build(args.review, args.output)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
