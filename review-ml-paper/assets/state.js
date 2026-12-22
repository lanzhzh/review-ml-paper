// All input outside the original document is treated as plain data. Only ledger
// IDs that belong to this exact edition can influence the reading copy.
function reviewStore(catalog, notify) {
  const schema = "review-ml-paper/feedback-v1";
  const slot = document.getElementById("review-data");
  const documentId = slot.dataset.document;
  const initial = JSON.parse(slot.textContent);
  const storageKey = [schema, documentId, initial.copy || "original"].join(":");
  // Capture once, before the panel, navigation or previews alter the document.
  // Otherwise each save would bake in another copy of the live interface.
  const html = "<!doctype html>\n" + document.documentElement.outerHTML;
  const marker = slot.outerHTML;
  const blank = () => ({ reviewer: "", advance: false, records: new Map() });
  const undecided = { decision: "pending", comment: "" };
  const get = (id) => state.records.get(id) || undecided;
  let state = blank(),
    lastSaved = null,
    enabled = true;
  const fail = (message) => {
    throw new Error(message);
  };

  function parse(value) {
    if (value?.schema !== schema || !Array.isArray(value.entries))
      fail("Choose a review JSON file exported from this reader.");
    if (value.documentId !== documentId)
      fail("This review belongs to a different paper or revision.");
    if (
      typeof value.reviewer !== "string" ||
      value.reviewer.length > 100 ||
      value.entries.length > catalog.size
    )
      fail("Invalid reviewer name or entry count.");
    const parsed = blank();
    parsed.advance = value.advance === true;
    parsed.reviewer = value.reviewer;
    for (const row of value.entries) {
      const item = catalog.get(row?.id);
      if (
        !item ||
        parsed.records.has(row.id) ||
        typeof row.comment !== "string" ||
        !["pending", "accepted", "rejected"].includes(row.decision) ||
        (!item.action && row.decision !== "pending")
      )
        fail("Unknown, duplicate or invalid review entry.");
      parsed.records.set(row.id, {
        decision: row.decision,
        comment: row.comment,
      });
    }
    return parsed;
  }

  function serialize(expand = false) {
    const entries = [];
    for (const [id, record] of state.records) {
      entries.push({
        id,
        ...record,
        ...(expand ? catalog.get(id).exportInfo() : {}),
      });
    }
    return {
      schema,
      documentId,
      reviewer: state.reviewer,
      advance: state.advance,
      entries,
    };
  }

  function disable(reason) {
    enabled = false;
    notify(reason + " Export before closing.");
  }
  function save() {
    if (!enabled) return;
    try {
      if (localStorage.getItem(storageKey) !== lastSaved) {
        disable("Another tab changed this review. Your edits are in memory.");
        return;
      }
      const next = JSON.stringify(serialize());
      localStorage.setItem(storageKey, next);
      lastSaved = next;
      notify("");
    } catch {
      disable("Browser storage unavailable. Your edits are in memory.");
    }
  }
  if (initial.schema) state = parse(initial);
  try {
    lastSaved = localStorage.getItem(storageKey);
    if (lastSaved !== null) state = parse(JSON.parse(lastSaved));
    else {
      const key = storageKey + ":probe";
      localStorage.setItem(key, "1");
      localStorage.removeItem(key);
    }
    notify("");
  } catch {
    disable(
      lastSaved === null
        ? "Browser storage unavailable."
        : "Couldn’t read saved edits. The previous copy is untouched.",
    );
  }

  function set(id, changes) {
    const next = { ...get(id), ...changes };
    if (next.comment || next.decision !== "pending")
      state.records.set(id, next);
    else state.records.delete(id);
    save();
  }

  function combine(other) {
    const records = new Map(state.records);
    let conflicts = 0;
    for (const [id, incoming] of other.records) {
      const mine = get(id);
      if (!state.records.has(id)) {
        const annotate =
          incoming.comment &&
          other.reviewer.trim() &&
          other.reviewer !== state.reviewer;
        records.set(
          id,
          annotate
            ? {
                ...incoming,
                comment: "[" + other.reviewer.trim() + "]\n" + incoming.comment,
              }
            : incoming,
        );
        continue;
      }
      const conflict =
        mine.decision !== "pending" &&
        incoming.decision !== "pending" &&
        mine.decision !== incoming.decision;
      if (conflict) conflicts++;
      const different = incoming.comment && incoming.comment !== mine.comment;
      const note =
        conflict || different
          ? "[" +
            (other.reviewer.trim() || "Imported review") +
            " · " +
            incoming.decision +
            "]" +
            (different ? "\n" + incoming.comment : "")
          : "";
      const comment = [
        mine.comment,
        conflict ? "[Your decision · " + mine.decision + "]" : "",
        note,
      ]
        .filter(Boolean)
        .join("\n\n");
      const decision = conflict
        ? "pending"
        : mine.decision === "pending"
          ? incoming.decision
          : mine.decision;
      records.set(id, { comment, decision });
    }
    return { conflicts, merged: { ...state, records } };
  }

  function download(kind) {
    const link = document.createElement("a");
    const asHtml = kind === "html";
    let data;
    if (asHtml) {
      const copy = Array.from(crypto.getRandomValues(new Uint32Array(4))).join(
        "-",
      );
      const json = JSON.stringify({ ...serialize(), copy }).replace(
        /</g,
        "\\u003c",
      );
      const start = marker.indexOf(">") + 1;
      const inner =
        marker.slice(0, start) + json + marker.slice(marker.lastIndexOf("</"));
      data = html.replace(marker, () => inner);
    } else {
      data = JSON.stringify(
        { ...serialize(true), exportedAt: new Date().toISOString() },
        null,
        2,
      );
    }
    link.href = URL.createObjectURL(
      new Blob([data], {
        type: asHtml ? "text/html;charset=utf-8" : "application/json",
      }),
    );
    link.download = "review-" + documentId.slice(0, 8) + "." + kind;
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(link.href), 30000);
  }

  return {
    get,
    set,
    parse,
    combine,
    download,
    get state() {
      return state;
    },
    apply(next) {
      state = next;
      save();
    },
  };
}
