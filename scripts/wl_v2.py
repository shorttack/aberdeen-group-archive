#!/usr/bin/env python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces wl_v1.py, which is kept unchanged.
"""
wl_v2.py — row CLI for the v2.2 worklist (_master_worklist.csv + _master_sessions.csv).

  wl show [--today] [--status S] [--release R] [--tag T] [--section X] [--all]
  wl get <id>
  wl add --title "..." [--body ..] [--section ..] [--release ..] [--priority N]
         [--owner ..] [--estimate ..] [--tags a,b] [--blocked-on ..] [--notes ..]
  wl close <id> [--note "..."]          status=done, session_closed=today
  wl defer <id> [--note "..."]          status=deferred
  wl drop  <id> [--note "..."]          status=dropped
  wl edit  <id> --field value [...]     any column except id
  wl session --focus-short ".." [--focus-body ..] [--apm AM|PM] [--ship-state ..] [--log-ref ..]

Write rules (archive invariants): every write backs up the CSV first to
<archive>/Claude-Only/backups/worklist_<utc>/ (git-ignored, never /tmp), writes with
csv.QUOTE_ALL, preserves row order, and re-reads the file to verify the row count.
Reads never write anything.

Default paths: --archive ~/Desktop/Archive/aberdeen-group-archive
Suggested alias (Mac):  alias wl='/usr/local/bin/python3 ~/Desktop/Archive/scripts/wl_v2.py'
"""
import argparse, csv, datetime, shutil, sys, textwrap
from pathlib import Path

WL_COLS = ["id", "title", "body", "section", "target_release", "status", "priority", "blocked_on",
           "owner", "estimate", "tags", "session_added", "session_closed", "notes"]
SS_COLS = ["session_date", "apm", "focus_short", "focus_body", "ship_state_at_close", "decisions_log_ref"]
STATUS = {"open", "in_progress", "done", "deferred", "dropped"}


def today():
    return datetime.datetime.now().strftime("%Y-%m-%d")


def read(path, cols):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as fh:
        r = csv.DictReader(fh)
        if r.fieldnames != cols:
            sys.exit(f"Schema mismatch in {path.name}: {r.fieldnames} != {cols}")
        return list(r)


def write(path, cols, rows, archive):
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    if path.exists():
        bdir = archive.parent / "Claude-Only" / "backups" / f"worklist_{stamp}"
        if not (archive.parent / "Claude-Only").exists():
            bdir = archive / "Claude-Only" / "backups" / f"worklist_{stamp}"
        bdir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, bdir / path.name)
    tmp = path.with_suffix(".csv.tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, quoting=csv.QUOTE_ALL)
        w.writeheader(); w.writerows(rows)
    tmp.replace(path)
    if len(read(path, cols)) != len(rows):
        sys.exit("Row-count verification failed after write — restore from backup.")


def find(rows, rid):
    for r in rows:
        if r["id"] == rid:
            return r
    sys.exit(f"No worklist row with id '{rid}'. Try: wl show --all | grep <word>")


def show(rows, a):
    sel = rows
    if not a.all:
        sel = [r for r in sel if r["status"] in ("open", "in_progress")]
    if a.today:
        sel = [r for r in sel if r["priority"] in ("1", "2") or r["status"] == "in_progress"]
    if a.status:
        sel = [r for r in rows if r["status"] == a.status]
    if a.release:
        sel = [r for r in sel if r["target_release"] == a.release]
    if a.section:
        sel = [r for r in sel if r["section"] == a.section]
    if a.tag:
        sel = [r for r in sel if a.tag in r["tags"].split(",")]
    sel = sorted(sel, key=lambda r: (r["priority"] or "9", r["target_release"], r["id"]))
    for r in sel:
        print(f"P{r['priority'] or '-'} {r['status']:<11} {r['id']:<55} {r['title'][:70]}")
    print(f"-- {len(sel)} rows")


def main():
    ap = argparse.ArgumentParser(prog="wl")
    ap.add_argument("--archive", default="~/Desktop/Archive/aberdeen-group-archive")
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("show")
    for f in ("--status", "--release", "--tag", "--section"):
        s.add_argument(f)
    s.add_argument("--today", action="store_true"); s.add_argument("--all", action="store_true")
    g = sp.add_parser("get"); g.add_argument("id")
    ad = sp.add_parser("add")
    ad.add_argument("--id"); ad.add_argument("--title", required=True)
    for f in ("--body", "--section", "--release", "--priority", "--owner", "--estimate", "--tags", "--blocked-on", "--notes"):
        ad.add_argument(f, default="")
    for c in ("close", "defer", "drop"):
        x = sp.add_parser(c); x.add_argument("id"); x.add_argument("--note", default="")
    e = sp.add_parser("edit"); e.add_argument("id")
    for c in WL_COLS[1:]:
        e.add_argument("--" + c.replace("_", "-"))
    se = sp.add_parser("session")
    se.add_argument("--focus-short", required=True)
    for f in ("--focus-body", "--apm", "--ship-state", "--log-ref", "--date"):
        se.add_argument(f, default="")
    a = ap.parse_args()

    archive = Path(a.archive).expanduser().resolve()
    wl_path, ss_path = archive / "_master_worklist.csv", archive / "_master_sessions.csv"
    rows = read(wl_path, WL_COLS)

    if a.cmd == "show":
        return show(rows, a)
    if a.cmd == "get":
        r = find(rows, a.id)
        for c in WL_COLS:
            v = r[c]
            print(f"{c:>15}: " + (textwrap.indent(v, " " * 17).lstrip() if "\n" in v else v))
        return
    if a.cmd == "add":
        import re
        rid = a.id or re.sub(r"[^a-z0-9.]+", "-", a.title.lower()).strip("-")[:60]
        if any(r["id"] == rid for r in rows):
            sys.exit(f"id '{rid}' already exists (ids are never reused) — pass --id")
        if a.priority and a.priority not in {"1", "2", "3", "4"}:
            sys.exit("priority must be 1-4")
        rows.append(dict(id=rid, title=a.title, body=a.body, section=a.section, target_release=a.release,
                         status="open", priority=a.priority or "4", blocked_on=a.blocked_on, owner=a.owner,
                         estimate=a.estimate, tags=a.tags, session_added=today(), session_closed="", notes=a.notes))
        write(wl_path, WL_COLS, rows, archive); print(f"added {rid}"); return
    if a.cmd in ("close", "defer", "drop"):
        r = find(rows, a.id)
        r["status"] = {"close": "done", "defer": "deferred", "drop": "dropped"}[a.cmd]
        if a.cmd == "close":
            r["session_closed"] = today()
        if a.note:
            r["notes"] = (r["notes"] + " | " if r["notes"] else "") + f"{today()}: {a.note}"
        write(wl_path, WL_COLS, rows, archive); print(f"{a.id} -> {r['status']}"); return
    if a.cmd == "edit":
        r = find(rows, a.id); changed = []
        for c in WL_COLS[1:]:
            v = getattr(a, c)
            if v is not None:
                if c == "status" and v not in STATUS:
                    sys.exit(f"status must be one of {sorted(STATUS)}")
                r[c] = v; changed.append(c)
        if not changed:
            sys.exit("nothing to edit")
        write(wl_path, WL_COLS, rows, archive); print(f"{a.id}: edited {', '.join(changed)}"); return
    if a.cmd == "session":
        ss = read(ss_path, SS_COLS)
        ss.append(dict(session_date=a.date or today(), apm=a.apm, focus_short=a.focus_short[:80],
                       focus_body=a.focus_body, ship_state_at_close=a.ship_state, decisions_log_ref=a.log_ref))
        write(ss_path, SS_COLS, ss, archive); print("session row added"); return


if __name__ == "__main__":
    main()
