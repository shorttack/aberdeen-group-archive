#!/usr/local/bin/python3
"""write_study_verdict_rule_a_v3.py - compute a study's prescience verdict from its
scored observations (Rule A) and write it into _master_studies.csv.

v3 (2026-12-25): v2 hard-coded the suffix "Hybrid memoir: curated observations only." on every
rationale, which is wrong for any other study. v3 takes the suffix from --note (default: none).
Everything else is unchanged from v2.

v2 fixes v1, which rewrote the whole file with CRLF line endings. v2 keeps the
file's own line endings, refuses to write if any other row would change, and puts
its backup in Perplexity_Only/backups instead of the public repo folder.
Rule A and the rationale wording are unchanged.

Rule A: used = scores that are not blank and not -1 (prefiltered)
  none used -> not-applicable; mean >= 3.5 -> high; mean >= 2.0 -> medium; else low

Usage:
  write_study_verdict_rule_a_v3.py --study <study_id>            # dry-run
  write_study_verdict_rule_a_v3.py --study <study_id> --commit
"""
import argparse, csv, datetime as dt, io, os, shutil, statistics, sys
from pathlib import Path


def dump(header, rows, eol):
    b = io.StringIO(newline="")
    w = csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator=eol)
    w.writerow(header)
    w.writerows(rows)
    return b.getvalue().encode("utf-8")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--study", required=True)
    p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
    p.add_argument("--backups", default=str(Path.home() / "Archive/Perplexity_Only/backups"))
    p.add_argument("--note", default="", help="sentence appended to the rationale")
    p.add_argument("--commit", action="store_true")
    a = p.parse_args()
    csv.field_size_limit(10**9)
    arc = Path(a.archive).expanduser()
    used = []
    with open(arc / "_master_prescience_scores.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["study_id"] != a.study:
                continue
            try:
                s = float((r.get("prescience_score") or "").strip())
            except ValueError:
                continue
            if s != -1:
                used.append(s)
    mean = statistics.mean(used) if used else None
    verdict = ("not-applicable" if mean is None else "high" if mean >= 3.5
               else "medium" if mean >= 2.0 else "low")
    shown = "n/a" if mean is None else f"{mean:.2f}"
    rationale = (f"Rule A over {len(used)} scored obs (Pass C v7): mean={shown} -> {verdict} "
                 f"[high>=3.5, medium>=2.0]." + (f" {a.note.strip()}" if a.note.strip() else ""))

    master = arc / "_master_studies.csv"
    raw = master.read_bytes()
    eol = "\r\n" if raw.split(b"\n", 1)[0].endswith(b"\r") else "\n"
    header, *rows = csv.reader(io.StringIO(raw.decode("utf-8"), newline=""), strict=True)
    if dump(header, rows, eol) != raw:
        sys.exit("ERROR: a write would reformat unrelated rows; nothing written")
    c = {n: i for i, n in enumerate(header)}
    hit = [r for r in rows if r[c["study_id"]] == a.study]
    if len(hit) != 1:
        sys.exit(f"ERROR: study found {len(hit)} times; nothing written")
    print(f"Mode: {'COMMIT' if a.commit else 'DRY-RUN'}\nStudy: {a.study}\nScores used: {len(used)}, mean {shown}")
    changed = 0
    for col, new in (("prescience", verdict), ("prescience_rationale", rationale)):
        old = hit[0][c[col]]
        changed += old != new
        print(f"{col}:\n  before: {old}\n  after:  {new}")
        hit[0][c[col]] = new
    print(f"Rows: {len(rows)} -> {len(rows)}; columns: {len(header)}; cells changed: {changed}")
    if not a.commit:
        print("DRY-RUN - no files written.")
        return
    if not changed:
        print("Already current; nothing written.")
        return
    b = Path(a.backups).expanduser()
    b.mkdir(parents=True, exist_ok=True)
    bak = b / f"{master.name}.bak_verdict_v2_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    shutil.copy2(master, bak)
    tmp = master.with_name(master.name + ".tmp_verdict_v2")
    tmp.write_bytes(dump(header, rows, eol))
    shutil.copymode(master, tmp)
    os.replace(tmp, master)
    print(f"Backup: {bak}\nWrote: {master}")


if __name__ == "__main__":
    main()
