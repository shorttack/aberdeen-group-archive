#!/usr/local/bin/python3
"""finish_fault_tolerant_wars_v3.py - correct the Tandem revenue passage in The Last Call (wording approved by Pete, 2026-12-26 1:24 PM).

Tandem's 10-K for fiscal 1995 shows revenue holding up while profit collapsed. Adds it as reference 17.
Writes v7 of the final and the same text to the public copy; v6 is left alone. Dry run by default; --commit backs up and writes."""
import re, shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
F = R.parent / "Kastner_Only/Memoirs, Volume 2/final"
OLD, NEW = F / "the_fault_tolerant_wars_v6_edited.md", F / "the_fault_tolerant_wars_v7_edited.md"
PKG = R / "kastner-author/2026-kastner-fault-tolerant-wars"
BAK = R.parent / "Perplexity_Only/backups/finish_fault_tolerant_wars_v3_20261226"
A = ("The numbers tell a merciless story. After reaching $1.9 billion in 1990, Tandem's revenues softened materially through the early nineties, "
     "declining as the company struggled to defend both its price points and its positioning against the open-systems juggernaut [1]. "
     "The decline was not a cliff — it was an erosion, which in some ways was worse.")
B = ("The numbers tell a merciless story, but not on the top line. Revenue crept from $1.9 billion in 1990 to $2.3 billion in 1995. "
     "Profit is where it hurt: Tandem lost $41 million in 1992 and $518 million in 1993, as the company struggled to defend both its price points "
     "and its positioning against the open-systems juggernaut [17]. The decline was not a cliff — it was an erosion of margins, which in some ways was worse.")
REF = ("\n17. Tandem Computers Incorporated. Form 10-K for the fiscal year ended September 30, 1995. Filed December 8, 1995. "
       "https://www.sec.gov/Archives/edgar/data/315180/0000950149-95-000859.txt\n")
old = OLD.read_text(encoding="utf-8")
assert old == (PKG / "source/original_text.md").read_text(encoding="utf-8") and not NEW.exists() and old.count(A) == 1
new = old.replace(A, B).rstrip() + "\n" + REF
body, lst = new.split("### Citations")
used = {int(x) for x in re.findall(r"\[(\d+)\]", body[body.index("# The Last Call"):])}
assert used == {int(x) for x in re.findall(r"^(\d+)\. ", lst, re.M)} == set(range(1, 18)), used
r = (PKG / "README.md").read_text(encoding="utf-8"); assert r.count(OLD.name) == 1
if "--commit" in sys.argv:
    BAK.mkdir(parents=True); shutil.copytree(PKG / "source", BAK / "source"); shutil.copy2(PKG / "README.md", BAK)
    NEW.write_text(new, encoding="utf-8")
    for x in ("original_text.md", "_raw_text.txt"): (PKG / "source" / x).write_text(new, encoding="utf-8")
    (PKG / "README.md").write_text(r.replace(OLD.name, NEW.name), encoding="utf-8")
print("17 references, all cited;", "COMMITTED" if "--commit" in sys.argv else "DRY RUN")
