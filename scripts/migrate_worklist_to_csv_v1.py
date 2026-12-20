#!/usr/bin/env python3
"""
migrate_worklist_to_csv_v1.py — DRAFT migration of in-process/WORKLIST.md into the
two v2.2 worklist tables locked in the 2026-07-30 decision
(docs/decisions/decisions_log_entry_2026_07_30_new_day_local_migration_and_worklist_csv_v1.md):

  _master_worklist.csv  (14 cols: id,title,body,section,target_release,status,priority,
                         blocked_on,owner,estimate,tags,session_added,session_closed,notes)
  _master_sessions.csv  (6 cols: session_date,apm,focus_short,focus_body,
                         ship_state_at_close,decisions_log_ref)

This produces DRAFTS for Pete's review — the decision says classification of
priority / release / tags needs Pete's judgment. Every machine-proposed value is a
starting point; `notes` records the source line range so each row can be checked
against the Markdown.

Rules (deterministic, no LLM):
  * Each `### <heading>` under a task section (v1.6 / v1.7 / v1.8+ / maintenance /
    deferred / backlog) becomes one task row; its body (incl. nested checkboxes)
    goes to `body`.
  * Each top-level `- [ ]` / `- [x]` bullet NOT inside a ### task becomes a row.
  * `### <date> … focus` blocks and `## Session <date> — Done this session` /
    `### <date> AM|PM — …` blocks under Done become session rows.
  * status: ✅ SHIPPED / DONE / COMPLETED / [x] → done; "superseded" → dropped;
    under "Not on the list / explicitly deferred" → deferred; else open.
  * section/target_release from the parent `## ` heading.
  * priority default 4 (later) for open rows, blank for closed; owner/estimate blank.
  * tags: keyword hits (pipeline, pass-c, wiki, skill, bridge, florida, embeddings,
    prescience, quotations, entities, memoir, ingest).

Writes ONLY to --out-dir (default: print summary). Never touches WORKLIST.md or the
archive root. Promotion of reviewed drafts to the archive root is a separate step.

Usage (Mac):
  cd ~/Desktop/Archive/aberdeen-group-archive
  /usr/local/bin/python3 scripts/migrate_worklist_to_csv_v1.py \
     --worklist in-process/WORKLIST.md --out-dir ../Perplexity_Only/worklist_migration_v1
"""
import argparse, collections, csv, re
from pathlib import Path

WL_COLS = ["id", "title", "body", "section", "target_release", "status", "priority", "blocked_on",
           "owner", "estimate", "tags", "session_added", "session_closed", "notes"]
SS_COLS = ["session_date", "apm", "focus_short", "focus_body", "ship_state_at_close", "decisions_log_ref"]

DATE = re.compile(r"(20\d\d-\d\d-\d\d)")
APM = re.compile(r"\b(AM|PM|late-AM|early-AM|overnight)\b", re.I)
TAGS = {
    "pipeline": r"phase [1-6]|pipeline|orchestrator|01_load|02_build|03_generate|04_generate|06_emit",
    "pass-c": r"pass c|sonar|prescience_scores", "prescience": r"prescience|rule a|verdict",
    "wiki": r"wiki|vault|kw ask|kw_ask|kw note|kw_note", "embeddings": r"embed|bge-m3",
    "skill": r"\bskill\b", "bridge": r"bridge|mcp", "florida": r"florida",
    "quotations": r"quotation", "entities": r"entit|alias|tech_id|entity_id",
    "memoir": r"memoir", "ingest": r"ingest", "masters": r"master csv|_master_",
}


def section_release(sec):
    s = sec.lower()
    for k, v in [("v1.6", "v1.6"), ("v1.7", "v1.7"), ("v1.8", "strategic"), ("strategic", "strategic"),
                 ("maintenance", "hygiene"), ("deferred", "deferred"), ("backlog", "backlog"), ("next up", "next-up")]:
        if k in s:
            return v
    return ""


def section_slug(sec):
    s = sec.lower()
    for k, v in [("not on the list", "deferred"), ("v1.6", "v1.6"), ("v1.7", "v1.7"), ("v1.8", "v1.8+"),
                 ("maintenance", "maintenance"), ("backlog", "backlog"), ("next up", "next-up"), ("done", "done")]:
        if k in s:
            return v
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:30]


def slug(text, used):
    base = re.sub(r"[`*_~\[\]()✅🔴#:]", "", text.lower())
    base = re.sub(r"[^a-z0-9.]+", "-", base).strip("-")[:60].strip("-") or "item"
    s, i = base, 2
    while s in used:
        s = f"{base}-{i}"; i += 1
    used.add(s)
    return s


def status_of(title, body, sec):
    t = (title + " " + body[:200]).lower()
    if "not on the list" in sec.lower() or "explicitly deferred" in sec.lower():
        return "deferred"
    if re.search(r"✅|\bshipped\b|\bdone\b|\bcompleted\b|^\s*\[x\]", title.lower()):
        return "done"
    if "superseded" in title.lower():
        return "dropped"
    return "open"


def clean_title(t):
    t = re.sub(r"\*\*|__", "", t).strip()
    t = re.sub(r"\s+", " ", t)
    if len(t) <= 140:
        return t, ""
    cut = t[:140].rsplit(" ", 1)[0]
    return cut + " …", t


def tags_of(text):
    t = text.lower()
    return ",".join(k for k, rx in TAGS.items() if re.search(rx, t))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--worklist", required=True)
    ap.add_argument("--out-dir", default=None)
    a = ap.parse_args()
    lines = Path(a.worklist).read_text(encoding="utf-8").split("\n")

    # locate ## sections
    secs = [(i, l[3:].strip()) for i, l in enumerate(lines) if l.startswith("## ")]
    secs.append((len(lines), "<eof>"))
    tasks, sessions, used = [], [], set()
    ship_state = next((l.split(":**", 1)[-1].strip() for l in lines if l.startswith("**Current ship state:**")), "")

    for (s0, sname), (s1, _) in zip(secs, secs[1:]):
        sl = section_slug(sname)
        is_done_sec = sl == "done" or sname.lower().startswith("session ")
        is_next = sl == "next-up"
        block = lines[s0 + 1:s1]
        heads = [(j, l[4:].strip()) for j, l in enumerate(block) if l.startswith("### ")]
        heads.append((len(block), None))
        # top-level checkboxes before the first ### (or in sections with no ###)
        pre_end = heads[0][0]
        for j in range(pre_end):
            m = re.match(r"^- \[( |x)\] (.*)", block[j])
            if m:
                title, full = clean_title(m.group(2))
                st = "done" if m.group(1) == "x" else status_of(title, "", sname)
                d = DATE.search(title)
                tasks.append(dict(id=slug(title, used), title=title, body=full,
                                  section=sl, target_release=section_release(sname), status=st,
                                  priority="" if st != "open" else "4", blocked_on="", owner="", estimate="",
                                  tags=tags_of(title), session_added="", session_closed=d.group(1) if (d and st == "done") else "",
                                  notes=f"src WORKLIST.md L{s0 + 2 + j}; top-level checkbox"))
        for (h0, htitle), (h1, _) in zip(heads, heads[1:]):
            body = "\n".join(block[h0 + 1:h1]).strip("\n")
            src = f"src WORKLIST.md L{s0 + 2 + h0}-L{s0 + 1 + h1}"
            d = DATE.search(htitle)
            if re.search(r"backlog items raised", htitle, re.I):
                is_collection = True
            else:
                is_collection = False
            if is_collection or is_done_sec or (is_next and re.search(r"focus|next session", htitle, re.I)):
                # open checkboxes inside session narratives / backlog lists become their own task rows
                sdate = d.group(1) if d else (DATE.search(sname).group(1) if DATE.search(sname) else "")
                for k, l in enumerate(block[h0 + 1:h1]):
                    m = re.match(r"^\s{0,3}- \[( |x)\] (.*)", l)
                    if not m or (m.group(1) == "x" and not is_collection):
                        continue
                    title, full = clean_title(m.group(2))
                    st = "done" if m.group(1) == "x" else "open"
                    tasks.append(dict(id=slug(title, used), title=title, body=full,
                                      section="next-up" if is_next else ("backlog" if is_collection else sl),
                                      target_release="", status=st, priority="4" if st == "open" else "",
                                      blocked_on="", owner="", estimate="", tags=tags_of(title),
                                      session_added=sdate, session_closed="",
                                      notes=f"src WORKLIST.md L{s0 + 3 + h0 + k}; checkbox inside '{htitle[:60]}'"))
                if is_collection:
                    continue
                ap_ = APM.search(htitle)
                sessions.append(dict(session_date=d.group(1) if d else (DATE.search(sname).group(1) if DATE.search(sname) else ""),
                                     apm=(ap_.group(1).upper() if ap_ else ""),
                                     focus_short=re.sub(r"\s+", " ", htitle)[:80], focus_body=body,
                                     ship_state_at_close="", decisions_log_ref=src))
                continue
            st = status_of(htitle, body, sname)
            n_open = len(re.findall(r"^\s*- \[ \]", body, re.M))
            n_done = len(re.findall(r"^\s*- \[x\]", body, re.M))
            if st == "open" and n_done and not n_open:
                st = "done"
            tasks.append(dict(id=slug(re.sub(r"^\d+[a-z]?\.\s*", "", htitle), used), title=clean_title(htitle)[0],
                              body=body, section=sl, target_release=section_release(sname), status=st,
                              priority="" if st != "open" else "4", blocked_on="", owner="", estimate="",
                              tags=tags_of(htitle + " " + body), session_added="",
                              session_closed=d.group(1) if (d and st == "done") else "",
                              notes=f"{src}; nested checkboxes open={n_open} done={n_done}"))
    if sessions:
        sessions[0]["ship_state_at_close"] = ship_state

    c = collections.Counter(t["status"] for t in tasks)
    print(f"tasks: {len(tasks)}  {dict(c)}   sessions: {len(sessions)}")
    print("by section:", dict(collections.Counter(t["section"] for t in tasks)))
    raw_open = sum(1 for l in lines if re.match(r"^\s*- \[ \]", l))
    raw_done = sum(1 for l in lines if re.match(r"^\s*- \[x\]", l))
    print(f"source checkboxes: open={raw_open} done={raw_done} (nested ones live inside task bodies)")
    if a.out_dir:
        out = Path(a.out_dir).expanduser(); out.mkdir(parents=True, exist_ok=True)
        for fn, cols, rows in [("_master_worklist_DRAFT_v1.csv", WL_COLS, tasks), ("_master_sessions_DRAFT_v1.csv", SS_COLS, sessions)]:
            with open(out / fn, "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=cols, quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(rows)
        print(f"drafts written to {out}")


if __name__ == "__main__":
    main()
