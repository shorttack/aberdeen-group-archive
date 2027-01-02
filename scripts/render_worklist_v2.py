#!/usr/bin/env python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces render_worklist_v1.py, which is kept unchanged.
"""
render_worklist_v2.py — regenerate in-process/WORKLIST.md (a VIEW) from
_master_worklist.csv + _master_sessions.csv. Nobody hand-edits the rendered file.

Dry-run by default: prints the Markdown to stdout. --write writes the file
(backing the previous version up to Claude-Only/backups/ first).

Usage (Mac):
  cd ~/Desktop/Archive/aberdeen-group-archive
  /usr/local/bin/python3 scripts/render_worklist_v2.py --archive .            # preview
  /usr/local/bin/python3 scripts/render_worklist_v2.py --archive . --write    # write
"""
import argparse, collections, csv, datetime, shutil
from pathlib import Path

PRI = {"1": "Today", "2": "This week", "3": "This release", "4": "Later", "": "Unprioritised"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--archive", default=".")
    ap.add_argument("--out", default="in-process/WORKLIST.md")
    ap.add_argument("--sessions", type=int, default=5, help="recent sessions to show")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    root = Path(a.archive).expanduser().resolve()
    W = list(csv.DictReader(open(root / "_master_worklist.csv", newline="", encoding="utf-8")))
    S_path = root / "_master_sessions.csv"
    S = list(csv.DictReader(open(S_path, newline="", encoding="utf-8"))) if S_path.exists() else []
    S = sorted(S, key=lambda r: (r["session_date"], r["apm"]), reverse=True)

    c = collections.Counter(r["status"] for r in W)
    last = S[0] if S else {}
    md = ["# Kastner Aberdeen Archive — Active Worklist", "",
          "> Rendered view. Source of truth: `_master_worklist.csv` + `_master_sessions.csv` at the repo root.",
          "> Edit with `wl` (scripts/wl_v2.py), then re-render. Do not hand-edit this file.", "",
          f"**Last updated:** {last.get('session_date', '')} {last.get('apm', '')} ({last.get('focus_short', '')})".rstrip(),
          "", f"**Current ship state:** {last.get('ship_state_at_close', '') or '—'}", "",
          f"**Counts:** {c.get('open', 0)} open · {c.get('in_progress', 0)} in progress · {c.get('done', 0)} done · "
          f"{c.get('deferred', 0)} deferred · {c.get('dropped', 0)} dropped", "", "## Next up", ""]
    live = [r for r in W if r["status"] in ("open", "in_progress")]
    for p in ["1", "2", "3", "4", ""]:
        grp = sorted([r for r in live if (r["priority"] or "") == p], key=lambda r: (r["target_release"], r["id"]))
        if not grp:
            continue
        md += [f"### P{p or '-'} — {PRI[p]} ({len(grp)})", ""]
        for r in grp:
            meta = " · ".join(x for x in [r["target_release"], r["tags"], ("owner " + r["owner"]) if r["owner"] else "",
                                          ("blocked on " + r["blocked_on"]) if r["blocked_on"] else ""] if x)
            box = "[~]" if r["status"] == "in_progress" else "[ ]"
            md.append(f"- {box} **{r['title']}** `{r['id']}`" + (f" — {meta}" if meta else ""))
        md.append("")
    md += ["## Recent sessions", ""]
    for s in S[:a.sessions]:
        md += [f"### {s['session_date']} {s['apm']} — {s['focus_short']}".rstrip(), ""]
        if s["focus_body"]:
            md += [s["focus_body"].strip(), ""]
        if s["decisions_log_ref"]:
            md += [f"Decisions log: `{s['decisions_log_ref']}`", ""]
    closed = sorted([r for r in W if r["status"] in ("done", "deferred", "dropped")],
                    key=lambda r: r["session_closed"], reverse=True)
    md += ["## Closed (most recent 40)", ""]
    for r in closed[:40]:
        md.append(f"- [x] {r['title']} `{r['id']}` — {r['status']} {r['session_closed']}".rstrip())
    md += ["", f"_Rendered {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%dT%H:%MZ} by render_worklist_v2.py_", ""]
    text = "\n".join(md)
    if not a.write:
        print(text); return
    out = root / a.out
    if out.exists():
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        b = (root.parent / "Claude-Only" if (root.parent / "Claude-Only").exists() else root / "Claude-Only") / "backups" / f"worklist_render_{stamp}"
        b.mkdir(parents=True, exist_ok=True); shutil.copy2(out, b / out.name)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(md)} lines)")


if __name__ == "__main__":
    main()
