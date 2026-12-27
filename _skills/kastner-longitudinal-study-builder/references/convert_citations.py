#!/usr/local/bin/python3
"""convert_citations.py - turn [study-<id>] and [ext-<key>] tags into superscript numbers with a ## Citations list.

  convert_citations.py TAGGED.md OUT.md [--sources sources.json] [--footer footer.md] [--masters _master_studies.csv]

Numbers follow first appearance. Repeats side by side collapse; different cites side by side are joined by a thin space.
sources.json maps each outside source to its citation text: {"ext-openpa": "OpenPA, \\"PA-RISC and Itanium\\" - https://..."}.
The footer may use @@N (archive studies cited) and @@E (outside sources cited).
Stops without writing if a study id is not in the masters, an ext key has no text, or OUT.md already exists."""
import argparse, csv, json, re, sys
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("tagged"); p.add_argument("out"); p.add_argument("--sources"); p.add_argument("--footer")
p.add_argument("--masters", default=str(Path.home() / "Archive/aberdeen-group-archive/_master_studies.csv"))
a = p.parse_args()
if Path(a.out).exists():
    sys.exit(f"ABORT {a.out} exists; use a new version number")
csv.field_size_limit(10**9)
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
EXT = json.loads(Path(a.sources).read_text(encoding="utf-8")) if a.sources else {}
with open(a.masters, encoding="utf-8-sig", newline="") as f:
    TITLES = {r["study_id"]: (r["title"], r["date"][:4]) for r in csv.DictReader(f)}
TAG = r"\[(?:study|ext)-(?:[^\[\]]|\[[^\]]*\])+\]"  # some study ids contain [1]
order = []


def number(tag):
    if tag not in order:
        order.append(tag)
    return str(order.index(tag) + 1).translate(SUP)


def replace(m):
    seen = []
    for t in re.findall(TAG, m.group(0)):
        if not seen or seen[-1] != t[1:-1]:
            seen.append(t[1:-1])
    return "\u2009".join(number(t) for t in seen)


text = re.sub(rf" *(?:{TAG} ?)*{TAG}", replace, Path(a.tagged).read_text(encoding="utf-8"))
bad = [t for t in order if (t[6:] not in TITLES if t.startswith("study-") else t not in EXT)]
if bad:
    alias = Path(a.masters).parent / "alias-maps/study_alias_map_v1.csv"
    if alias.exists():
        with open(alias, encoding="utf-8-sig", newline="") as f:
            kept = {"study-" + r["old_study_id"]: "study-" + r["kept_study_id"] for r in csv.DictReader(f)}
        bad = [f"{t} (merged into {kept[t]})" if t in kept else t for t in bad]
    sys.exit(f"ABORT unknown citations: {bad}")
lines = ["", "## Citations", ""]
for i, t in enumerate(order, 1):
    lines.append(f"{i}. {TITLES[t[6:]][0]} ({TITLES[t[6:]][1]}). `{t}`" if t.startswith("study-") else f"{i}. {EXT[t]}")
n = sum(t.startswith("study-") for t in order)
foot = ""
if a.footer:
    foot = "\n---\n\n" + Path(a.footer).read_text(encoding="utf-8").replace("@@N", str(n)).replace("@@E", str(len(order) - n))
Path(a.out).write_text(text.rstrip() + "\n" + "\n".join(lines) + "\n" + foot, encoding="utf-8")
print(f"{len(order)} citations: {n} archive studies, {len(order) - n} outside sources; unused sources: {sorted(set(EXT) - set(order))}")
