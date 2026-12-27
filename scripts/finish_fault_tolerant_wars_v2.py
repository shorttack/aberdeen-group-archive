#!/usr/local/bin/python3
"""finish_fault_tolerant_wars_v2.py - three factual fixes Pete approved for The Last Call (2026-12-26, 12:15 PM).

1. $1.9B in 1990 is no longer called the peak (fiscal 1995 was $2.285B). 2. The seed money and the marathon joke cite
reference 1; the board seat in the same sentence cites reference 4. 3. Pieper is thirty-nine, not forty.
Writes v6 of the final and the same text to the public copy; v5 is left alone. Dry run by default; --commit backs up and writes."""
import re, shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
F = R.parent / "Kastner_Only/Memoirs, Volume 2/final"
OLD, NEW = F / "the_fault_tolerant_wars_v5_edited.md", F / "the_fault_tolerant_wars_v6_edited.md"
PKG = R / "kastner-author/2026-kastner-fault-tolerant-wars"
BAK = R.parent / "Perplexity_Only/backups/finish_fault_tolerant_wars_v2_20261226"
FIX = [("approximately $1.9 billion, its historic high-water mark [1]", "approximately $1.9 billion [1]"),
       ("After peaking at $1.9 billion in 1990,", "After reaching $1.9 billion in 1990,"),
       ("by his own accounting — retained a seat on the board [2].", "by his own accounting [1] — retained a seat on the board [4]."),
       ("a $1.05 million seed round [2]", "a $1.05 million seed round [1]"),
       ("Forty years old, Dutch-born", "Thirty-nine years old, Dutch-born")]


def swap(t, pairs):
    for a, b in pairs:
        assert t.count(a) == 1, (a, t.count(a))
        t = t.replace(a, b); print(f"- {a}\n+ {b}")
    return t


old = OLD.read_text(encoding="utf-8")
assert old == (PKG / "source/original_text.md").read_text(encoding="utf-8") and not NEW.exists()
new = swap(old, FIX)
body, lst = new.split("### Citations")
used = {int(x) for x in re.findall(r"\[(\d+)\]", body[body.index("# The Last Call"):])}
assert used == {int(x) for x in re.findall(r"^(\d+)\. ", lst, re.M)} == set(range(1, 17)), used
readme = swap((PKG / "README.md").read_text(encoding="utf-8"), [(OLD.name, NEW.name)])
if "--commit" in sys.argv:
    BAK.mkdir(parents=True); shutil.copytree(PKG / "source", BAK / "source"); shutil.copy2(PKG / "README.md", BAK)
    NEW.write_text(new, encoding="utf-8")
    for x in ("original_text.md", "_raw_text.txt"): (PKG / "source" / x).write_text(new, encoding="utf-8")
    (PKG / "README.md").write_text(readme, encoding="utf-8")
print("COMMITTED" if "--commit" in sys.argv else "DRY RUN")
