"""Optional offline acceptance test. Requires Python Playwright and Chromium."""

import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples/review.json"


def generate(tmp, name, source):
    dest = tmp / name
    subprocess.run(
        [
            sys.executable,
            ROOT / "review-ml-paper/scripts/render_review.py",
            source,
            dest,
        ],
        check=True,
    )
    return (dest / "review.html").as_uri()


def save(page, button, path):
    with page.expect_download() as event:
        page.locator(button).click()
    event.value.save_as(path)


def exercise(browser, tmp):
    url = generate(tmp, "first", EXAMPLE)
    context = browser.new_context(offline=True, viewport={"width": 1280, "height": 800})
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.on(
        "request",
        lambda r: (
            errors.append(r.url) if r.url.startswith(("http:", "https:")) else None
        ),
    )
    page.set_default_timeout(3000)
    page.goto(url)
    page.click("#highlight")
    expect(page.locator("#highlight")).to_have_attribute("aria-pressed", "true")
    page.click("#read-T1")
    page.keyboard.press("ArrowRight")
    expect(page.locator("#entry h3")).to_contain_text("S2")
    page.keyboard.press("r")
    expect(page.locator("#read-S2")).to_contain_text("twice as fast")
    page.keyboard.press("c")
    note = '</script><script>alert(1)</script> $& "中文"'
    page.fill("#comment", note)
    page.keyboard.press("ArrowLeft")
    expect(page.locator("#entry h3")).to_contain_text("S2")
    page.reload()
    page.click("#read-S2")
    expect(page.locator("#comment")).to_have_value(note)
    page.click("#save")
    page.fill("#reviewer", "Reader One")
    saved = tmp / "saved.html"
    export = tmp / "feedback.json"
    save(page, "#snapshot", saved)
    save(page, "#export", export)
    record = json.loads(export.read_text(encoding="utf-8"))["entries"][0]
    assert (record["id"], record["decision"], record["comment"]) == (
        "S2",
        "rejected",
        note,
    )
    page.goto(saved.as_uri())
    page.click("#read-S2")
    expect(page.locator("#comment")).to_have_value(note)
    page.click("#accept")
    expect(page.locator("#read-S2")).to_contain_text("18 to 9 ms")
    page.fill("#comment", "Second reader")
    page.click("#save")
    page.set_input_files("#file", export)
    page.click("#merge")
    page.click("#done")
    page.click("#read-S2")
    expect(page.locator("#reset")).to_be_disabled()
    merged = page.input_value("#comment")
    assert "Second reader" in merged and note in merged
    page.click("#save")
    page.set_input_files("#file", export)
    page.once("dialog", lambda dialog: dialog.accept())
    page.click("#replace")
    page.click("#done")
    expect(page.locator("#read-S2")).to_contain_text("twice as fast")
    page.click("#browse")
    page.fill("#search", "S3")
    expect(page.locator("#entry h3")).to_contain_text("S3")
    expect(page.locator("#search")).to_be_focused()
    page.fill("#search", "")
    page.select_option("#filter", "queries")
    expect(page.locator("#entry h3")).to_contain_text("Q1")
    expect(page.locator("#accept")).not_to_be_visible()
    page.keyboard.press("Escape")
    page.select_option("#outline", "part-2")
    expect(page.locator("#part-2")).to_be_in_viewport()
    page.set_viewport_size({"width": 390, "height": 844})
    page.click("#highlight")
    page.click("#read-S5")
    page.click("#reject")
    expect(page.locator("#read-S5")).to_contain_text("every deployed")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert (
        page.locator("#read-S5").bounding_box()["y"]
        < page.locator("#panel").bounding_box()["y"]
    )
    page.keyboard.press("ArrowRight")
    page.click("#reject")
    expect(page.locator("#read-S6 span")).to_have_text("")
    page.click("#reset")
    expect(page.locator("#read-S6")).to_contain_text("distinct queries")
    other = tmp / "other.json"
    other.write_text(
        EXAMPLE.read_text(encoding="utf-8").replace("Draft 2", "Draft 3"),
        encoding="utf-8",
    )
    page.goto(generate(tmp, "other", other))
    page.click("#save")
    page.set_input_files("#file", export)
    expect(page.locator("#import-status")).to_contain_text("Cannot import")
    expect(page.locator("#merge")).not_to_be_visible()
    assert not errors, errors
    no_storage = browser.new_page(offline=True)
    no_storage.add_init_script(
        "Object.defineProperty(window, 'localStorage', {get(){throw Error('blocked')}})"
    )
    no_storage.goto(url)
    expect(no_storage.locator("#warning")).to_contain_text("unavailable")
    no_storage.click("#read-S2")
    no_storage.click("#accept")
    no_storage.click("#save")
    save(no_storage, "#export", tmp / "memory.json")
    memory = json.loads((tmp / "memory.json").read_text(encoding="utf-8"))
    assert memory["entries"][0]["decision"] == "accepted"

    # Embed an image made solely from the demo. The handoff must survive moving
    # the HTML away from its source image and from the original browser profile.
    graphic = tmp / "plot.png"
    no_storage.click("#done")
    no_storage.locator("article table").screenshot(path=graphic)
    sample = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    sample["sections"][1]["units"][0].update(
        image=graphic.name, alt="Measurements", type="figure"
    )
    fixture = tmp / "chart.json"
    fixture.write_text(json.dumps(sample), encoding="utf-8")
    standalone = generate(tmp, "with-image", fixture)
    graphic.unlink()
    page.goto(standalone)
    page.click(".enlarge")
    assert page.locator("#zoom img").evaluate("img => img.naturalWidth > 0")
    page.keyboard.press("Escape")
    assert not errors, errors
    plain = browser.new_page(java_script_enabled=False, offline=True)
    plain.goto(url)
    plain.click("#read-T1")
    expect(plain.locator("#edit-T1")).to_be_in_viewport()
    expect(plain.locator("#tools")).not_to_be_visible()


if __name__ == "__main__":
    with TemporaryDirectory() as folder, sync_playwright() as pw:
        browser = pw.chromium.launch()
        exercise(browser, Path(folder))
        browser.close()
    print(
        "Offline desktop, phone, export, import, image, blocked storage and no-script checks passed."
    )
