#!/usr/local/bin/python3
"""finish_fault_tolerant_wars_v1.py - finish The Fault-Tolerant Wars (Pete, 2026-12-26).

Corrects four publication dates in The Last Call's reference list, adds reference 16 for the [citation] placeholder, corrects 2004 to 1994 for the Tandem board talk, and fixes typos. Writes v5 of the final and the same
text to the public copy. v4 is left alone. Dry run by default; --commit backs up the public copy and writes."""
import difflib, re, shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
M = R.parent / "Kastner_Only/Memoirs, Volume 2"
OLD, NEW = M / "final/the_fault_tolerant_wars_v4_edited.md", M / "final/the_fault_tolerant_wars_v5_edited.md"
PKG = R / "kastner-author/2026-kastner-fault-tolerant-wars"
BAK = R.parent / "Perplexity_Only/backups/finish_fault_tolerant_wars_v1_20261226"


def swap(t, pairs):
    for a, b in pairs:
        assert t.count(a) == 1, (a, t.count(a))
        t = t.replace(a, b)
    return t


TEXT = [("TopGun OPTP benchmarks", "TopGun OLTP benchmarks"),
        ("superior EC pice-performance in transacion processing", "superior DEC price-performance in transaction processing"),
        ("technology ideas ideas lived", "technology ideas lived"),
        ("My Stratus boss, Nicholas Bologna's", "My Stratus boss Nicholas Bologna's"),
        ("around Labor day of 1994", "around Labor Day of 1994"),
        ("September 27, 2004", "September 27, 1994"),
        ("Surfing the Parallel Architectures [citation]", "Surfing the Parallel Architectures [16]"),
        ("venture capitol firm", "venture capital firm"),
        ("transaction processsing exceeding well", "transaction processing exceedingly well"),
        ("especially by X86 servers", "especially by x86 servers"),
        ("the Non-Stop message-passing", "the NonStop message-passing"),
        ("distributed message-pasing", "distributed message-passing"),
        ("markets. nothing was said", "markets. Nothing was said"),
        ("enabling Compaq than HP", "enabling Compaq then HP")]
REFS = [("CNET, June 22, 1997", "CNET, June 23, 1997"), ("*Los Angeles Times*, June 23, 1997", "*Los Angeles Times*, June 24, 1997"),
        ("*Tech Monitor*, March 12, 1996", "*Tech Monitor*, March 13, 1996"), ("Post*, January 15, 1996", "Post*, January 16, 1996")]
old = OLD.read_text(encoding="utf-8")
assert old == (PKG / "source/original_text.md").read_text(encoding="utf-8")
new = swap(old, TEXT + REFS).rstrip()
new += "\n\n16. Kastner, Peter S. *Surfing the Parallel Architectures*. Presentation to the Tandem board, September 27, 1994. `study-1994-surfing-the-parallel-architectures--c52d66`\n"
body, lst = new.split("### Citations")
last = body[body.index("# The Last Call"):]
used, have = ({int(x) for x in re.findall(p, s, re.M)} for p, s in ((r"\[(\d+)\]", last), (r"^(\d+)\. ", lst)))
assert used == have == set(range(1, 17)), (used, have)
for l in difflib.unified_diff(old.splitlines(), new.splitlines(), lineterm="", n=0):
    if l[0] in "+-": print(l[:110])
print(len(TEXT), "text fixes;", len(have), "references, all cited")
assert not NEW.exists()
if "--commit" in sys.argv:
    BAK.mkdir(parents=True); shutil.copytree(PKG / "source", BAK / "source"); shutil.copy2(PKG / "README.md", BAK)
    NEW.write_text(new, encoding="utf-8")
    for x in ("original_text.md", "_raw_text.txt"): (PKG / "source" / x).write_text(new, encoding="utf-8")
    r = PKG / "README.md"; r.write_text(swap(r.read_text(encoding="utf-8"), [("the_fault_tolerant_wars_v3_edited.md", NEW.name)]), encoding="utf-8")
print("COMMITTED" if "--commit" in sys.argv else "DRY RUN")
