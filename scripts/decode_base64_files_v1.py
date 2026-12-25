#!/usr/local/bin/python3
"""decode_base64_files_v1.py - turn study files that were saved base64-encoded back into readable text.
Covers tracked .md, .txt, .csv, .json and .py files whose whole content is valid base64 of UTF-8 text. The check is exact:
re-encoding the result must give the original. Dry-run by default; --commit writes one zip backup first."""
import base64, datetime as dt, re, subprocess, sys, zipfile
from collections import Counter
from pathlib import Path
R = Path(__file__).resolve().parent.parent; fix = {}
for f in subprocess.run(["git", "ls-files", "-z"], cwd=R, capture_output=True, text=True, check=True).stdout.split("\0"):
    p = R / f
    if not f.endswith((".md", ".txt", ".csv", ".json", ".py")) or not p.is_file() or p.is_symlink(): continue
    q = re.sub(rb"\s+", b"", p.read_bytes())
    if len(q) < 80 or len(q) % 4 or not re.fullmatch(rb"[A-Za-z0-9+/]+={0,2}", q): continue
    d = base64.b64decode(q)
    try: d.decode("utf-8")
    except UnicodeDecodeError: print("not text, skipped:", f); continue
    if base64.b64encode(d) == q and b"\0" not in d: fix[f] = d
print(len(fix), "encoded files", dict(Counter(Path(f).name if "/data/" not in f else "data/" + Path(f).name for f in fix)))
if "--commit" not in sys.argv: print("DRY-RUN"); sys.exit()
z = R.parent / "Perplexity_Only/backups" / f"decode_base64_files_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}.zip"
with zipfile.ZipFile(z, "x", zipfile.ZIP_DEFLATED) as q:
    for f in fix: q.write(R / f, f)
for f, d in fix.items(): (R / f).write_bytes(d)
print("COMMITTED; backup", z)
