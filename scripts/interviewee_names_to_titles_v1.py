#!/usr/bin/env python3
"""Replace survey interviewees' names with job title and company in the masters (Pete approved 2026-12-23).

Names are read from a private key file, never written here. Covers entity ids, entity names, abstracts, notes
and score rationales. Cell text only: no rows or columns change. Dry-run by default; --commit backs up to
../Perplexity_Only/backups and writes.
"""
import argparse, csv, datetime, io, re, shutil
from pathlib import Path
csv.field_size_limit(10**9)
ROOT = Path(__file__).resolve().parent.parent
KEY = Path.home() / "Repos/kastner-restricted-sources/maxtor-storage/INTERVIEWEE_KEY.csv"
KEEP = {"john-foley-iweek"}  # a journalist
KEEP_STUDY = {"2004-obian-advisory-board-9ebf6a"}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--commit", action="store_true"); ap.add_argument("--key", default=str(KEY))
    a = ap.parse_args()
    key = list(csv.DictReader(open(a.key, newline="", encoding="utf-8")))
    phrases = list(csv.DictReader(open(Path(a.key).with_name("INTERVIEWEE_KEY_PHRASES.csv"), newline="", encoding="utf-8")))
    ids = {k["old_id"]: k["new_id"] for k in key}; names = {k["old_name"]: k["new_name"] for k in key}
    files = sorted(ROOT.glob("_known_*.csv")) + sorted(ROOT.glob("_master_*.csv")) + sorted(ROOT.glob("other-authors/_known_*.csv"))
    out = {}
    for f in files:
        raw = f.read_bytes().decode("utf-8")
        if not any(k["surname"] in raw or k["old_id"] in raw for k in key): continue
        nl = "\r\n" if "\r\n" in raw[:20000] else "\n"
        rows = list(csv.reader(io.StringIO(raw, newline=""))); head = rows[0]
        if head[0] == "entity_id":
            have = {r[0] for r in rows}; clash = {o for o, n in ids.items() if o in have and n in have}; assert not clash, clash
        n, new = 0, [head]
        for r in rows[1:]:
            q = list(r)
            if r[0] not in KEEP | KEEP_STUDY:
                for i, c in enumerate(r):
                    if head[i] == "author": continue
                    c = ids.get(c, names.get(c, c))
                    for k in key:
                        c = c.replace(k["old_id"], k["new_id"]).replace(k["abstract_from"], k["abstract_to"])
                        if k["study_id"] in r or r[0].startswith(k["study_id"]) or head[i] in ("notes", "all_values"):
                            if k["surname"] in c and "@" not in c:
                                c = re.sub(r"(^|[.!?|] +)" + k["surname"] + r"\b", r"\1The interviewee", c)
                                c = re.sub(r"\b" + k["surname"] + r"\b", "the interviewee", c)
                    for ph in phrases:
                        if r[0].startswith(ph["study_id"]): c = c.replace(ph["from"], ph["to"])
                    if c != r[i]: print(f"  {r[0][-55:]} [{head[i]}] ...{c[:150]!r}")
                    q[i] = c
            n += q != r; new.append(q)
        if not n: continue
        assert [len(x) for x in rows] == [len(x) for x in new]
        buf = io.StringIO(newline=""); csv.writer(buf, quoting=csv.QUOTE_ALL, lineterminator=nl).writerows(new)
        out[f] = buf.getvalue().encode(); print(f"{f.relative_to(ROOT)}: rows {len(rows)-1} -> {len(new)-1}, changed {n}")
    if not a.commit: print("DRY-RUN"); return
    bk = ROOT.parent / "Perplexity_Only/backups" / f"interviewee_names_{datetime.datetime.now(datetime.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f, d in out.items():
        b = bk / f.relative_to(ROOT); b.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, b); f.write_bytes(d)
    print("COMMITTED; backups", bk)
if __name__ == "__main__": main()
