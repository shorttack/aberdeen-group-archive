#!/usr/local/bin/python3
# v7 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces write_study_verdict_rule_a_v6.py, which is kept unchanged.
"""write_study_verdict_rule_a_v7.py - compute study prescience verdicts from scored
observations (Rule A) and write them into _master_studies.csv.

v6 (2026-12-28): studies rated by the evidence rule (rationale starts "Evidence rule over") are never
written here; their scores and ratings come from apply_evidence_scores_v2.py.

v5 (2026-12-25): adds --include-authored. With --all, a hand-written verdict that disagrees
with Rule A is replaced too; the old verdict and its reasoning are kept word for word after
the rule text. Hand-written verdicts that agree, and studies with a rebuttal on file
(_master_player_rebuttals.csv), are left alone. Counts only row_class=scored, as the audit does.

v4 (2026-12-25): Rule A now leaves out 0 ("cannot assess") as well as -1 (prefiltered).
v1-v3 averaged 0 in as a real score, pulling study means down. This mirrors the
short-horizon convention, where sentinels (-1, -2, -99) never enter a mean.
v4 also adds --all, which recomputes every study whose current rationale was written
by Rule A. Studies with hand-written (authored) verdicts are reported, never written.
Any note after the rule text in an existing rationale is kept.
Line-ending and byte-parity safeguards are unchanged from v2/v3.

Rule A v4: used = scores that are numeric and not -1 and not 0
  fewer than --min-used used -> not-applicable;
  mean >= --high -> high; mean >= --medium -> medium; else low
  defaults (approved 2026-12-25): --min-used 5, --high 4.2, --medium 3.0

Usage:
  write_study_verdict_rule_a_v7.py --study <study_id> [--note "..."]      # dry-run
  write_study_verdict_rule_a_v7.py --all --report <csv>                    # dry-run
  add --commit to write
"""
import argparse, collections, csv, datetime as dt, io, os, re, shutil, statistics, sys
from pathlib import Path

REBUTTALS = "_master_player_rebuttals.csv"
EXCLUDED = {-1.0, 0.0}
CFG = {"min_used": 5, "high": 4.2, "medium": 3.0}
NOTE_PATTERNS = (
    re.compile(r"^Rule A over .*?\[(?:min \d+ used, )?high>=[\d.]+, medium>=[\d.]+\]\.\s*(.*)$", re.S),
    re.compile(r"^Rule A: no usable scored obs[^.]*-> not-applicable\.\s*(.*)$", re.S),
)


def dump(header, rows, eol):
    b = io.StringIO(newline="")
    w = csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator=eol)
    w.writerow(header)
    w.writerows(rows)
    return b.getvalue().encode("utf-8")


def verdict_for(scores):
    used = [s for s in scores if s not in EXCLUDED]
    mean = statistics.mean(used) if used else None
    v = ("not-applicable" if len(used) < CFG["min_used"] else "high" if mean >= CFG["high"]
         else "medium" if mean >= CFG["medium"] else "low")
    return used, mean, v


def rationale_for(used, mean, v, note):
    shown = "n/a" if mean is None else f"{mean:.2f}"
    return (f"Rule A over {len(used)} scored obs (Pass C v7; 0 and -1 excluded): mean={shown} -> {v} "
            f"[min {CFG['min_used']} used, high>={CFG['high']}, medium>={CFG['medium']}]." + (f" {note.strip()}" if note.strip() else ""))


def existing_note(rat):
    for p in NOTE_PATTERNS:
        m = p.match(rat or "")
        if m:
            return True, m.group(1).strip()
    return False, ""


def main():
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--study")
    g.add_argument("--all", action="store_true")
    p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
    p.add_argument("--backups", default=str(Path.home() / "Archive/Claude-Only/backups"))
    p.add_argument("--note", default=None, help="--study only: note appended (default: keep existing)")
    p.add_argument("--report", help="--all: CSV listing every study and its before/after")
    p.add_argument("--min-used", type=int, default=CFG["min_used"])
    p.add_argument("--high", type=float, default=CFG["high"])
    p.add_argument("--medium", type=float, default=CFG["medium"])
    p.add_argument("--include-authored", action="store_true", help="--all: also replace disagreeing hand-written verdicts")
    p.add_argument("--commit", action="store_true")
    a = p.parse_args()
    CFG.update(min_used=a.min_used, high=a.high, medium=a.medium)
    csv.field_size_limit(10**9)
    arc = Path(a.archive).expanduser()

    scores = collections.defaultdict(list)
    with open(arc / "_master_prescience_scores.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["row_class"] != "scored":
                continue
            try:
                scores[r["study_id"]].append(float((r.get("prescience_score") or "").strip()))
            except ValueError:
                continue

    with open(arc / REBUTTALS, newline="", encoding="utf-8-sig") as f:
        rebut = {r["study_id"] for r in csv.DictReader(f)}

    master = arc / "_master_studies.csv"
    raw = master.read_bytes()
    eol = "\r\n" if raw.split(b"\n", 1)[0].endswith(b"\r") else "\n"
    header, *rows = csv.reader(io.StringIO(raw.decode("utf-8"), newline=""), strict=True)
    if dump(header, rows, eol) != raw:
        sys.exit("ERROR: a write would reformat unrelated rows; nothing written")
    c = {n: i for i, n in enumerate(header)}
    ids = [r[c["study_id"]] for r in rows]
    if len(set(ids)) != len(ids):
        sys.exit("ERROR: duplicate study_id in master; nothing written")

    targets = rows if a.all else [r for r in rows if r[c["study_id"]] == a.study]
    if not a.all and len(targets) != 1:
        sys.exit(f"ERROR: study found {len(targets)} times; nothing written")

    evidence = [r for r in targets if r[c["prescience_rationale"]].startswith("Evidence rule over ")]
    if evidence and not a.all:
        sys.exit("ERROR: this study is rated by the evidence rule; nothing written")
    targets = [r for r in targets if not r[c["prescience_rationale"]].startswith("Evidence rule over ")]
    print(f"Evidence-rule studies left alone: {len(evidence)}")

    report, changed_cells, tier = [], 0, collections.Counter()
    for r in targets:
        sid = r[c["study_id"]]
        old_v, old_rat = r[c["prescience"]], r[c["prescience_rationale"]]
        managed, note = existing_note(old_rat)
        if a.note is not None:
            note = a.note
        s = scores.get(sid, [])
        old_used = [x for x in s if x != -1.0]
        old_mean = statistics.mean(old_used) if old_used else None
        used, mean, new_v = verdict_for(s)
        n_zero = sum(1 for x in s if x == 0.0)
        swap = a.all and a.include_authored and not managed and old_v != new_v and sid not in rebut
        if swap:
            note = f"Replaces the earlier hand-written verdict '{old_v}'. Its reasoning: {old_rat}"
        writable = managed or not a.all or swap
        new_rat = rationale_for(used, mean, new_v, note)
        action = "write (was hand-written)" if swap else "write" if writable else "report-only (authored verdict)"
        if writable:
            for col, new in (("prescience", new_v), ("prescience_rationale", new_rat)):
                if r[c[col]] != new:
                    changed_cells += 1
                    r[c[col]] = new
        if old_v != new_v:
            tier[(old_v, new_v, action)] += 1
        report.append({
            "study_id": sid, "action": action,
            "tier_before": old_v, "tier_after": new_v, "tier_changes": old_v != new_v,
            "n_scores": len(s), "n_zero_excluded": n_zero, "n_used_after": len(used),
            "mean_rule_a_old": "" if old_mean is None else f"{old_mean:.2f}",
            "mean_after": "" if mean is None else f"{mean:.2f}",
            "rationale_before": old_rat, "rationale_after": new_rat if writable else "",
        })

    mode = "COMMIT" if a.commit else "DRY-RUN"
    print(f"Mode: {mode}; studies examined: {len(targets)}; "
          f"Rule A-managed: {sum(1 for x in report if x['action'].startswith('write'))}; "
          f"authored: {sum(1 for x in report if not x['action'].startswith('write'))}")
    print(f"Tier changes (before -> after, action):")
    for (o, n_, act), k in sorted(tier.items(), key=lambda x: -x[1]):
        print(f"  {o:>15} -> {n_:<15} {k:>4}  {act}")
    print(f"Rows: {len(rows)} -> {len(rows)}; columns: {len(header)}; cells to change: {changed_cells}")
    if a.report:
        rp = Path(a.report).expanduser()
        rp.parent.mkdir(parents=True, exist_ok=True)
        with open(rp, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(report[0]))
            w.writeheader()
            w.writerows(report)
        print(f"Report: {rp}")
    if not a.all:
        x = report[0]
        print(f"before: {x['tier_before']} | {x['rationale_before']}\nafter:  {x['tier_after']} | {x['rationale_after']}")
    if not a.commit:
        print("DRY-RUN - no master written.")
        return
    if not changed_cells:
        print("Already current; nothing written.")
        return
    b = Path(a.backups).expanduser()
    b.mkdir(parents=True, exist_ok=True)
    bak = b / f"{master.name}.bak_verdict_v6_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    shutil.copy2(master, bak)
    tmp = master.with_name(master.name + ".tmp_verdict_v6")
    tmp.write_bytes(dump(header, rows, eol))
    shutil.copymode(master, tmp)
    os.replace(tmp, master)
    print(f"Backup: {bak}\nWrote: {master}")


if __name__ == "__main__":
    main()
