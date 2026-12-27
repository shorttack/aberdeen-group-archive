#!/usr/local/bin/python3
"""write_wiki_redirects_v2.py - write wiki/_redirects.md: every retired company, technology and study id and the page that replaced it, from alias-maps/.
Run after a full rebuild. Writes that one page only.
v2: page names follow the wiki rule (punctuation becomes a hyphen), and an id whose replacement was later removed says so."""
import csv, glob, re, sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]; W = Path.home() / "Repos/kastner-aberdeen-wiki/wiki"
def sl(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
def rd(f): return list(csv.DictReader(open(f, encoding="utf-8-sig", newline="")))
def table(title, pat, folder, pre=""):
    to = {}
    for f in sorted(glob.glob(str(A / "alias-maps" / pat))):
        for r in rd(f):
            if "old_study_id" in r: to[r["old_study_id"]] = r["kept_study_id"]; continue
            if r.get("disposition") != "MERGE_INTO": continue
            k = list(r); al = next(x for x in k if x.startswith("alias_") and x.endswith("_id")); to[r[al]] = r[al.replace("alias", "canonical")]
    L = [f"## {title}", "", "| Retired id | Now |", "|---|---|"]; miss = 0
    for a in sorted(to, key=str.lower):
        t = to[a]
        for _ in range(9): t = to.get(t, t)
        g = pre + sl(t); ok = (W / folder / f"{g}.md").exists(); miss += not ok
        L.append(f"| `{a}` | " + (f"[[{g}]]" if ok else f"`{t}`, since removed") + " |")
    print(title, len(to), "without a page:", miss); return L + [""]
out = ["---", 'title: "Retired ids and where they went"', 'slug: "_redirects"', 'page_type: "index"', "---", "", "# Retired ids and where they went", ""]
out += table("Companies and people", "entity_alias_map_*.csv", "entities") + table("Technologies", "tech_alias_map_*.csv", "technologies") + table("Studies", "study_alias_map_*.csv", "studies", "study-")
if "--dry-run" not in sys.argv: (W / "_redirects.md").write_text("\n".join(out), encoding="utf-8")
