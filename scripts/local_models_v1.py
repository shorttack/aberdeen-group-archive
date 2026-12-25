#!/usr/local/bin/python3
"""local_models_v1.py - which local model does which job. The one place to change a pick.

Picks come from the December 24, 2026 bakeoff (~/Archive/Perplexity_Only/bakeoff_20261224/BAKEOFF_RESULTS_v1.md).
Frozen until March 24, 2027 unless a pick keeps failing in real work or a newcomer beats it on the same test files.
  local_models_v1.py            list the picks and check they are installed, and that kw ask agrees
"""
import json, re, sqlite3, sys, urllib.request
from pathlib import Path
OLLAMA = "http://localhost:11434"
STORE = "/Volumes/Hub/Models/ollama"  # Pete keeps models off the internal drive
MIN_OLLAMA = (0, 40, 23)  # nemotron will not load on anything older
JOBS = {  # job: (model, backup)
    "sort": ("nemotron-3.5-decision:8b", "qwen3.6:27b-mlx"),          # forecast or not
    "source_check": ("nemotron-3.5-decision:8b", "qwen3.8:27b-mlx"),  # is the record supported by its source
    "source_recheck": ("qwen3.8:27b-mlx", None),                      # second look at flagged records; quotes the source
    "ask": ("qwen3.6:27b-mlx", "qwen3.5:27b-mlx"),                    # answers from retrieved pages
    "wiki": ("qwen3.6:27b-mlx", "qwen3.8:27b-mlx"),                   # wiki page summaries
    "voice": ("qwen3.6:35b-mlx", None),                               # drafts in Pete's voice (his pick, September 2026)
    "reel_read": ("qwen3.6:35b-mlx", "qwen3.8:27b-mlx"),              # hard microfilm pages; reel_ocr_v3.py carries its own copy
    "embed": ("bge-m3", None),                                        # search; the index needs 1,024 numbers per page
    "score": (None, None),                                            # prescience scoring: no local model is trusted
}
def model(job):
    m = JOBS[job][0]
    if not m: raise SystemExit(f"No local model is approved for '{job}'.")
    return m
def get(path): return json.load(urllib.request.urlopen(f"{OLLAMA}/{path}", timeout=10))
def check():
    v = get("api/version")["version"]; have = {m["name"] for m in get("api/tags")["models"]}; bad = 0
    ok = tuple(int(x) for x in re.findall(r"\d+", v)[:3]) >= MIN_OLLAMA; bad += not ok; print(f"Ollama {v}: {'ok' if ok else 'TOO OLD, nemotron needs 0.40.23'}")
    for j, (m, b) in JOBS.items():
        miss = bool(m) and not {m, m + ":latest"} & have; bad += miss; print(f"  {j:15}{m or 'none approved':27}{'MISSING' if miss else ''}  backup: {b or 'none'}")
    f = Path.home() / "Repos/kastner-aberdeen-wiki/scripts/kw_ask.py"  # it is in the other repo, so it carries its own copy
    m = re.search(r'^DEFAULT_LLM = "([^"]+)"', f.read_text(), re.M) if f.exists() else None
    if m: d = m.group(1) != JOBS["ask"][0]; bad += d; print(f"  {f.name}: {m.group(1)} {'DIFFERS from the ask pick' if d else 'agrees'}")
    db = Path.home() / "Library/Application Support/Ollama/db.sqlite"  # the app's own "model location" setting
    if db.exists():
        c = sqlite3.connect(f"file:{db}?mode=ro", uri=True); s = c.execute("select models from settings").fetchone()[0]; c.close(); d = s != STORE; bad += d
        print(f"  models stored in {s or '~/.ollama/models'}{'  WRONG, should be ' + STORE if d else ''}")
    return bad
if __name__ == "__main__": sys.exit(1 if check() else 0)
