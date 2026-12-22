// Until the reader initializes, every passage links to its static ledger entry.
(() => {
  const byId = id => document.getElementById(id);
  const catalog = new Map();
  for (const card of byId("ledger").querySelectorAll("section")) {
    const { key, choice } = card.dataset;
    const link = byId("read-" + key);
    const original = card.querySelector(".original")?.textContent || "";
    const proposed = card.querySelector(".proposed")?.textContent || "";
    catalog.set(key, {
      id: key, card, link, original, proposed, choice,
      action: !["retain", "verify"].includes(choice),
      exportInfo: () => ({
        location: card.querySelector(".location").textContent,
        recommendation: choice, original, proposed,
      }),
    });
  }
  const items = Array.from(catalog.values());
  const store = reviewStore(catalog, message => {
    byId("storage").textContent = message || "Autosaved in this browser. Export before moving the file.";
    byId("warning").textContent = message;
    byId("warning").hidden = !message;
  });
  const panel = byId("panel");
  const filter = byId("filter");
  const search = byId("search");
  const menu = byId("menu");
  const comment = byId("comment");
  const outline = byId("outline");
  const sections = Array.from(outline.options, option => byId(option.value));
  let current = null;
  let list = [];

  function selection() {
    const query = search.value.trim().toLowerCase();
    return items.filter(item => {
      if (query && !item.card.textContent.toLowerCase().includes(query)) return false;
      const { decision, comment } = store.get(item.id);
      switch (filter.value) {
        case "edits": return item.action;
        case "pending": return item.action && decision === "pending";
        case "queries": return item.choice === "verify";
        case "notes": return !!comment.trim();
        default: return true;
      }
    });
  }

  function preview(item) {
    const { decision, comment } = store.get(item.id);
    const { link, action, original, proposed } = item;
    link.querySelector("span").textContent = !action || decision === "rejected" ? original : proposed;
    link.dataset.status = decision;
    link.classList.toggle("annotated", !!comment.trim());
    link.classList.toggle("change", action);
    link.classList.toggle("query", item.choice === "verify");
  }

  function progress() {
    const total = items.filter(item => item.action).length;
    let yes = 0, no = 0, notes = 0;
    for (const record of store.state.records.values()) {
      if (record.decision === "accepted") yes++;
      if (record.decision === "rejected") no++;
      if (record.comment.trim()) notes++;
    }
    byId("progress").textContent = total ? (yes + no) + "/" + total : "";
    byId("summary").textContent = yes + " accepted · " + no + " rejected · " +
      (total - yes - no) + " pending · " + notes + " comments";
  }

  function sync() {
    items.forEach(preview);
    progress();
    byId("reviewer").value = store.state.reviewer;
    byId("advance").checked = store.state.advance;
  }

  function locate(link) {
    const top = byId("tools").offsetHeight + 24;
    const bottom = matchMedia("(max-width: 850px)").matches ? panel.getBoundingClientRect().top : innerHeight;
    const box = link.getBoundingClientRect();
    if (box.top < top || box.bottom > bottom - 20)
      window.scrollBy(0, box.top - top - Math.max(0, (bottom - top - box.height) / 3));
  }

  function show(item) {
    current?.link.classList.remove("selected");
    current = item;
    panel.hidden = false;
    byId("browse").setAttribute("aria-expanded", "true");
    document.body.classList.add("showing");
    const i = list.indexOf(item);
    byId("position").textContent = (i + 1) + " / " + list.length;
    byId("prev").disabled = i <= 0;
    byId("next").disabled = i < 0 || i === list.length - 1;
    byId("actions").hidden = !item?.action;
    byId("note").hidden = !item;
    const entry = byId("entry");
    if (!item) {
      entry.textContent = "No matches. Try another filter or search term.";
    } else {
      const copy = item.card.cloneNode(true);
      copy.removeAttribute("id");
      copy.querySelector(".back").remove();
      entry.replaceChildren(copy);
      const record = store.get(item.id);
      comment.value = record.comment;
      byId("accept").setAttribute("aria-pressed", record.decision === "accepted");
      byId("reject").setAttribute("aria-pressed", record.decision === "rejected");
      byId("reset").disabled = record.decision === "pending";
      item.link.classList.add("selected");
      locate(item.link);
    }
    byId("scroll").scrollTop = 0;
    if (document.activeElement !== search) panel.focus({preventScroll: true});
  }

  function close() {
    current?.link.classList.remove("selected");
    panel.hidden = true;
    byId("browse").setAttribute("aria-expanded", "false");
    document.body.classList.remove("showing");
    (current?.link || byId("browse")).focus({preventScroll: true});
    current = null;
  }

  function start() {
    list = selection();
    show(list[0]);
  }

  function step(direction) {
    const next = list[list.indexOf(current) + direction];
    if (next) show(next);
  }

  function decide(decision) {
    if (!current?.action) return;
    const i = list.indexOf(current);
    store.set(current.id, { decision });
    preview(current);
    progress();
    list = selection();
    if (!list.includes(current)) show(list[i] || list.at(-1));
    else if (store.state.advance && decision !== "pending" && list[i + 1]) step(1);
    else show(current);
  }

  for (const item of items) {
    item.link.onclick = event => {
      event.preventDefault();
      search.value = "";
      filter.value = item.action ? "edits" : "all";
      list = selection();
      show(item);
    };
  }
  byId("browse").onclick = () => {
    search.value = "";
    filter.value = items.some(item => item.action) ? "edits" : "all";
    start();
  };
  filter.onchange = start;
  search.oninput = start;
  byId("prev").onclick = () => step(-1);
  byId("next").onclick = () => step(1);
  byId("close").onclick = close;
  byId("accept").onclick = () => decide("accepted");
  byId("reject").onclick = () => decide("rejected");
  byId("reset").onclick = () => decide("pending");
  comment.oninput = () => {
    store.set(current.id, {comment: comment.value});
    current.link.classList.toggle("annotated", !!comment.value.trim());
    progress();
  };
  document.addEventListener("keydown", event => {
    if (panel.hidden || menu.open || byId("zoom").open || event.defaultPrevented ||
        event.altKey || event.ctrlKey || event.metaKey || event.isComposing) return;
    if (event.key === "Escape") {
      event.preventDefault();
      if (event.target === comment || event.target === search) panel.focus();
      else close();
      return;
    }
    if (event.target.matches("input, textarea, select") || event.repeat) return;
    switch (event.key.toLowerCase()) {
      case "arrowleft": step(-1); break;
      case "arrowright": step(1); break;
      case "a": decide("accepted"); break;
      case "r": decide("rejected"); break;
      case "u": decide("pending"); break;
      case "c": if (current) comment.focus(); break;
      default: return;
    }
    event.preventDefault();
  });

  function position() {
    const anchor = byId("tools").offsetHeight + 45;
    const atEnd = scrollY > 0 && innerHeight + scrollY >= document.documentElement.scrollHeight - 2;
    const reading = sections.filter(s => s.getBoundingClientRect().top <= anchor);
    outline.value = (atEnd ? sections.at(-1) : reading.at(-1) || sections[0]).id;
  }
  window.addEventListener("scroll", position, {passive: true});
  window.addEventListener("resize", position);
  outline.onchange = () => {
    const target = byId(outline.value);
    if (!panel.hidden) close();
    target.scrollIntoView();
  };
  byId("highlight").onclick = event => {
    const marked = document.body.classList.toggle("marked");
    event.currentTarget.setAttribute("aria-pressed", marked);
    if (marked && sections[0].getBoundingClientRect().top > innerHeight * 0.7)
      sections[0].scrollIntoView();
  };
  for (const img of document.querySelectorAll("article img")) {
    const button = document.createElement("button");
    button.className = "enlarge";
    button.setAttribute("aria-label", "Enlarge " + img.alt);
    img.replaceWith(button);
    button.append(img);
    button.onclick = () => {
      const zoom = byId("zoom");
      zoom.replaceChildren(byId("shrink"), img.cloneNode());
      zoom.showModal();
    };
  }
  byId("shrink").onclick = () => byId("zoom").close();

  byId("save").onclick = () => menu.showModal();
  byId("done").onclick = () => menu.close();
  byId("reviewer").oninput = event => store.apply({...store.state, reviewer: event.target.value});
  byId("advance").onchange = event => store.apply({...store.state, advance: event.target.checked});
  byId("export").onclick = () => store.download("json");
  byId("snapshot").onclick = () => store.download("html");

  const options = byId("import-options");
  const status = byId("import-status");
  const file = byId("file");
  file.onchange = async () => {
    const upload = file.files[0];
    options.hidden = true;
    if (!upload) return;
    try {
      const incoming = store.parse(JSON.parse(await upload.text()));
      if (upload !== file.files[0]) return;
      const { conflicts, merged } = store.combine(incoming);
      status.textContent = "Merge keeps both sets of comments. Conflicting decisions (" +
        conflicts + ") return to pending. Replace discards local decisions and notes.";
      options.hidden = false;
      function apply(state) {
        if (!panel.hidden) close();
        store.apply(state);
        sync();
        options.hidden = true;
        file.value = "";
        status.textContent = "Feedback imported.";
      }
      byId("merge").onclick = () => apply(merged);
      byId("replace").onclick = () => {
        if (confirm("Replace your decisions and comments with this file?")) apply(incoming);
      };
    } catch {
      status.textContent = "Cannot import. Choose a valid export from the same review.";
    }
  };
  menu.onclose = () => {
    options.hidden = true;
    status.textContent = "";
    file.value = "";
  };
  sync();
  byId("ledger").hidden = true;
  byId("tools").hidden = false;
  document.body.classList.add("active");
  position();
})();
