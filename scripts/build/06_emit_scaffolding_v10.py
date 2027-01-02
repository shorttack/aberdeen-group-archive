#!/usr/bin/env python3
"""
06_emit_scaffolding_v10.py (2027-01-01, written by the agent): v9 with AGENTS.md saying evidence scoring has run since December 2026
and describing the second search.

06_emit_scaffolding_v9.py (2026-12-28, written by the agent): v8 with the prescience section describing the
December 2026 evidence-based scores.

06_emit_scaffolding_v8.py (2026-12-26, written by the agent): v7, except an existing .gitignore is kept. Phase 6 only adds a
required line that is missing; v7 replaced the whole file and dropped the backup-file rules on every run.

06_emit_scaffolding_v7.py (2026-12-24, written by the agent): v6 with the prescience scorer named correctly
(sonar-reasoning-pro, per _master_prescience_scores.csv; v6 credited a local model and its kappa).

06_emit_scaffolding_v6.py (2026-12-15, written by the agent): identical to v2 except the
.gitignore template keeps data/embeddings.parquet and data/_validated/ excluded (v2 dropped
those lines on every run). v3-v5 are an older, separate lineage and are not the base.

06_emit_scaffolding_v1.py — Phase 6: README, AGENTS, chat-starter, Makefile,
verify + semantic_search scripts (v1.6).

Usage:
  python3 06_emit_scaffolding_v1.py --wiki ~/Desktop/kastner_wiki
"""
from __future__ import annotations
import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


README = """\
# Kastner Aberdeen Wiki — v1.6

Local-first research environment derived from the [aberdeen-group-archive](https://github.com/shorttack/aberdeen-group-archive)
master CSVs. Built by `kastner-wiki-builder` skill v2.

## What's new in v1.5

- **Prescience scores** from `sonar-reasoning-pro` (Pass C, May to December 2026)
- New 8th master ingested: `_master_prescience_scores.csv`
- New DuckDB views: `v_studies_with_prescience`, `v_top_prescient_studies`,
  `v_prescience_by_decade`, `v_low_confidence_prescience`
- New page subdir: `wiki/_prescient.md` (top 50 most prescient studies)
- Frontmatter on every page: `prescience_max`, `prescience_mean`,
  `prescience_obs_count`

## What's new in v1.6

- **Short-horizon (3-year / 5-year) prescience** — full-corpus rescore of every
  gradeable observation against what was actually true 3 and 5 years after each
  claim's anchor year (sonar-pro, 2026-06-29). Replaces the one-shot ~30-year
  verdict with researchable near-term verdicts.
- New master: `_master_prescience_short_horizon.csv` (17,030 obs; per-obs
  `prescience_3y` / `prescience_5y` + rationales, -1=prefiltered, -2=window not
  yet elapsed).
- Study-level SH verdicts in `_master_studies.csv`: `prescience_3y_enum` /
  `prescience_5y_enum` (+ rationales) for 792 gradeable studies.
- New DuckDB views: `v_prescience_sh`, `v_observations_with_sh`,
  `v_studies_with_sh_verdicts`, `v_sh_3y_distribution`, `v_sh_5y_distribution`.
- Study pages now carry a **Short-horizon prescience** section (3y/5y verdicts).

## Quick start

1. Open `wiki/` as an Obsidian vault.
2. Open `wiki/_index.md` and follow links.
3. From terminal: `python3 scripts/semantic_search.py "query"`.
4. From SQL: `duckdb db/kastner.duckdb` then `SELECT * FROM v_top_prescient_studies LIMIT 20`.

## File map

| Path | What |
|---|---|
| `wiki/` | Obsidian vault root — open this in Obsidian |
| `data/*.parquet` | Columnar copies of master CSVs |
| `db/kastner.duckdb` | Pre-built DuckDB with ~18 named views |
| `db/queries/*.sql` | Reusable query examples |
| `scripts/rebuild.py` | Full rebuild (rarely needed) |
| `scripts/verify.py` | Self-test |
| `scripts/semantic_search.py` | Local cosine-sim search |
| `build_manifest.json` | What was built, when, with what counts |
| `AGENTS.md` | LLM primer |
| `chat-starter.md` | Pre-warmed prompts |

## Rebuild

```bash
make rebuild
```

Or step-by-step:

```bash
python3 scripts/build/01_load_csvs_v1.py --archive ~/Desktop/Archive/aberdeen-group-archive --wiki .
python3 scripts/build/02_build_data_layer_v1.py --wiki .
python3 scripts/build/03_generate_vault_v1.py --wiki . [--skip-llm]
python3 scripts/build/04_generate_indices_v1.py --wiki .
python3 scripts/build/05_compute_embeddings_v1.py --wiki .
python3 scripts/build/06_emit_scaffolding_v1.py --wiki .
python3 scripts/verify.py --wiki .
```
"""


AGENTS = """\
# AGENTS.md — Kastner Aberdeen Wiki

LLM primer. Read this before answering questions against the wiki.

## What this repo is

A read-optimized snapshot of the Aberdeen Group archive (1979–2013) maintained
by Pete Kastner. Three persistent layers:

1. **Obsidian vault** at `wiki/` — human-friendly Markdown with wikilinks,
   Dataview queries, and YAML frontmatter.
2. **DuckDB** at `db/kastner.duckdb` — analytical queries against ~18 named views.
3. **Parquet** at `data/*.parquet` — direct columnar access.

## Prescience scoring (v1.5)

Observations that state a forecast, judgment or advice may have a prescience
score. Two methods are in use, and `scorer_version` in
`_master_prescience_scores.csv` tells them apart.

**`evidence_v1` (since December 2026, most rated studies).** Scored only from quoted
passages found by searching. The score is the median of GPT-6 Luna, MiniMax
M3.1 Flash and Muse Ember, or GPT-6.2 Sol's score for studies near the "high"
line, so half points occur. 5 = held up as stated, 4 = right in direction,
3 = mixed, 2 = mostly wrong, 1 = contradicted, 0 = not enough evidence,
-1 = not scored. A study needs 3 scored claims for a rating, and its
`study_prescience_rationale` starts "Evidence rule over". In batches after
January 1, 2027, a claim Sol finds too little evidence for gets a second search
by Claude Haiku and one more look by Sol.

**Older scores (May to December 2026)** came from `sonar-reasoning-pro` and use
the scale below. A study needs 5 usable scores.

Confidence is 1 (low) to 3 (high).

| Score | Meaning (older scores) |
|---:|---|
| 0 | Stated trivia / non-claim |
| 1 | Routine observation; uninteresting in hindsight |
| 2 | Reasonable take at the time |
| 3 | Notably right call |
| 4 | Prescient; ahead of consensus |
| 5 | Remarkably prescient; called something major early |

## Query recipes

### Top 20 most prescient studies
```sql
SELECT title, pub_year, prescience_max, prescience_mean
FROM v_top_prescient_studies LIMIT 20;
```

### Prescient observations from a single study
```sql
SELECT obs_id, prescience_score, prescience_rationale, metric_value
FROM v_observations
WHERE study_id = '<id>' AND prescience_score >= 4
ORDER BY prescience_score DESC;
```

### High-prescience studies by decade
```sql
SELECT decade, high_prescience_studies, studies_scored
FROM v_prescience_by_decade;
```

## Short-horizon prescience (3-year / 5-year) — v1.6

A full-corpus rescore (sonar-pro, 2026-06-29) grades each gradeable observation
against what was actually true 3 and 5 years after the claim's anchor year.
This replaces the one-shot ~30-year verdict (largely a gimmick) with
researchable near-term verdicts. Per-obs scores live in
`_master_prescience_short_horizon.csv`; study-level enums live in
`_master_studies.csv` as `prescience_3y_enum` / `prescience_5y_enum`.

Score sentinels: **-1** = prefiltered (too thin to grade), **-2** = window has
not yet elapsed (claim too recent to verify at that horizon).

### Studies prescient at 3 / 5 years
```sql
SELECT study_id, title, prescience_3y_enum, prescience_5y_enum
FROM v_studies_with_sh_verdicts
WHERE prescience_3y_enum = 'high' OR prescience_5y_enum = 'high'
ORDER BY study_id;
```

### 3-year score distribution (per observation)
```sql
SELECT prescience_3y, n FROM v_sh_3y_distribution ORDER BY prescience_3y;
```

### Observation-level 3y/5y scores joined to the obs
```sql
SELECT obs_id, study_id, prescience_3y, prescience_5y
FROM v_observations_with_sh
WHERE prescience_3y >= 4 OR prescience_5y >= 4
ORDER BY prescience_3y DESC, prescience_5y DESC;
```

## Naming conventions

- Slugs are lowercase-hyphenated and match CSV `*_id` columns.
- Study slugs are prefixed `study-`. Entities and technologies are not.
- Collection pages live at `wiki/collections/<type>.md`.
"""


CHAT_STARTER = """\
# Chat starter — Kastner Aberdeen Wiki

20 pre-warmed prompts. Triple mode: natural-language + SQL + Dataview.

## 1. What were the 5 most prescient studies?

**SQL**
```sql
SELECT title, pub_year, prescience_max, prescience_mean
FROM v_top_prescient_studies
ORDER BY prescience_mean DESC LIMIT 5;
```

**Dataview**
~~~dataview
TABLE prescience_max, prescience_mean, pub_year
FROM "studies"
WHERE prescience_max >= 4
SORT prescience_mean DESC
LIMIT 5
~~~

## 2. Show prescient observations about Oracle

**SQL**
```sql
SELECT o.obs_id, o.prescience_score, o.metric_value, o.prescience_rationale
FROM v_observations o
WHERE o.entity_id = 'oracle' AND o.prescience_score >= 4
ORDER BY o.prescience_score DESC;
```

## 3. Which decade had the most prescient calls?

```sql
SELECT decade, high_prescience_studies
FROM v_prescience_by_decade
ORDER BY high_prescience_studies DESC;
```

## 4. Which studies were prescient at 3 years? (v1.6)

**SQL**
```sql
SELECT study_id, title, prescience_3y_enum
FROM v_studies_with_sh_verdicts
WHERE prescience_3y_enum = 'high'
ORDER BY title;
```

## 5. Which studies were prescient at 5 years? (v1.6)

```sql
SELECT study_id, title, prescience_5y_enum
FROM v_studies_with_sh_verdicts
WHERE prescience_5y_enum = 'high'
ORDER BY title;
```

## 6. Show the 3-year vs 5-year score distribution (v1.6)

```sql
SELECT '3y' AS horizon, prescience_3y AS score, n FROM v_sh_3y_distribution
UNION ALL
SELECT '5y', prescience_5y, n FROM v_sh_5y_distribution
ORDER BY horizon, score;
```

## 7-20

(See `AGENTS.md` for query recipes; remaining prompts grow with usage.)
"""


MAKEFILE = """\
.PHONY: rebuild phase1 phase2 phase3 phase4 phase5 phase6 verify clean

ARCHIVE ?= ~/Desktop/Archive/aberdeen-group-archive

rebuild: phase1 phase2 phase3 phase4 phase5 phase6 verify

phase1:
\tpython3 scripts/build/01_load_csvs_v1.py --archive $(ARCHIVE) --wiki .

phase2:
\tpython3 scripts/build/02_build_data_layer_v1.py --wiki .

phase3:
\tpython3 scripts/build/03_generate_vault_v1.py --wiki .

phase3-fast:
\tpython3 scripts/build/03_generate_vault_v1.py --wiki . --skip-llm

phase4:
\tpython3 scripts/build/04_generate_indices_v1.py --wiki .

phase5:
\tpython3 scripts/build/05_compute_embeddings_v1.py --wiki .

phase6:
\tpython3 scripts/build/06_emit_scaffolding_v1.py --wiki .

verify:
\tpython3 scripts/verify.py --wiki .

clean:
\trm -rf wiki/ data/*.parquet db/ build_manifest.json
"""


VERIFY = '''#!/usr/bin/env python3
"""scripts/verify.py — Self-test for v1.6 wiki build."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

try:
    import duckdb
    import pandas as pd
except ImportError:
    sys.exit("ERROR: install duckdb + pandas")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wiki", required=True)
    args = ap.parse_args()
    wiki = Path(args.wiki).resolve()
    fails = []
    warns = []

    # 1. Required dirs
    for d in ("wiki", "data", "db"):
        if not (wiki / d).exists():
            fails.append(f"missing dir: {d}")

    # 2. Parquet files load
    parquets = ["studies", "entities", "technologies", "observations",
                "prescience_scores", "known_entities", "known_technologies",
                "collection_stats"]
    for name in parquets:
        p = wiki / "data" / f"{name}.parquet"
        if not p.exists():
            fails.append(f"missing parquet: {name}.parquet")
            continue
        try:
            df = pd.read_parquet(p)
            if len(df) == 0:
                warns.append(f"{name}.parquet has 0 rows")
        except Exception as e:
            fails.append(f"parquet read failed for {name}: {e}")

    # 3. DuckDB opens, views work
    db = wiki / "db" / "kastner.duckdb"
    if db.exists():
        try:
            con = duckdb.connect(str(db))
            for v in ["v_studies_with_prescience", "v_top_prescient_studies",
                      "v_prescience_by_decade", "v_observations_with_prescience",
                      "v_prescience_sh", "v_studies_with_sh_verdicts",
                      "v_sh_3y_distribution", "v_sh_5y_distribution"]:
                n = con.execute(f"SELECT COUNT(*) FROM {v}").fetchone()[0]
                if n == 0:
                    warns.append(f"view {v} returned 0 rows")
            con.close()
        except Exception as e:
            fails.append(f"DuckDB failure: {e}")

    # 4. Manifest exists
    mp = wiki / "build_manifest.json"
    if not mp.exists():
        fails.append("missing build_manifest.json")
    else:
        m = json.loads(mp.read_text())
        for ph in ("phase_1", "phase_2", "phase_3", "phase_4"):
            if ph not in m:
                fails.append(f"manifest missing {ph}")

    # 5. _prescient.md page exists
    if not (wiki / "wiki" / "_prescient.md").exists():
        fails.append("missing wiki/_prescient.md")

    print("=" * 60)
    print(f"VERIFY: {len(fails)} fails, {len(warns)} warns")
    print("=" * 60)
    for f in fails:
        print(f"  FAIL  {f}")
    for w in warns:
        print(f"  WARN  {w}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
'''


SEMANTIC_SEARCH = '''#!/usr/bin/env python3
"""scripts/semantic_search.py — Local cosine-sim search over the wiki."""
from __future__ import annotations
import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path

try:
    import pandas as pd
    import numpy as np
except ImportError:
    sys.exit("ERROR: install pandas + numpy")


OLLAMA_BASE = os.environ.get("OLLAMA_BASE", "http://localhost:11434")


def embed_query(text: str, model: str = "nomic-embed-text") -> list[float]:
    payload = json.dumps({"model": model, "prompt": text}).encode("utf-8")
    req = urllib.request.Request(
        f"{OLLAMA_BASE}/api/embeddings", data=payload,
        headers={"Content-Type": "application/json"}, method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))["embedding"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--wiki", default=".")
    args = ap.parse_args()
    wiki = Path(args.wiki).resolve()

    df = pd.read_parquet(wiki / "data" / "embeddings.parquet")
    df = df[df["dim"] > 0]
    M = np.vstack(df["embedding"].to_list())
    q = np.array(embed_query(args.query))
    sims = M @ q / (np.linalg.norm(M, axis=1) * np.linalg.norm(q) + 1e-9)
    df = df.assign(sim=sims).sort_values("sim", ascending=False).head(args.top)
    for _, r in df.iterrows():
        print(f"{r['sim']:.4f}  {r['path']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''


GITIGNORE = ["*.tmp", ".obsidian/workspace*", ".DS_Store", "*.bak", "*.bak_*", "*.bak-*", "commit_msg_*.txt",
             "data/embeddings.parquet", "data/_validated/"]


def keep_gitignore(path: Path) -> str:
    """Current .gitignore text, plus any required line it lacks."""
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    have = {l.strip() for l in text.splitlines()}
    missing = [l for l in GITIGNORE if l not in have]
    if not missing:
        return text
    return text + ("\n" if text and not text.endswith("\n") else "") + "\n".join(missing) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wiki", required=True)
    args = ap.parse_args()
    wiki = Path(args.wiki).resolve()

    (wiki / "scripts").mkdir(parents=True, exist_ok=True)
    (wiki / "scripts" / "build").mkdir(parents=True, exist_ok=True)

    files = {
        "README.md": README,
        "AGENTS.md": AGENTS,
        "chat-starter.md": CHAT_STARTER,
        "Makefile": MAKEFILE,
        # v6 (2026-12-15, agent): keep regenerated Phase 5 / staging outputs out of git
        ".gitignore": keep_gitignore(wiki / ".gitignore"),
        "scripts/verify.py": VERIFY,
        "scripts/semantic_search.py": SEMANTIC_SEARCH,
    }
    for rel, content in files.items():
        p = wiki / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(p.suffix + ".tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(content)
        os.replace(tmp, p)
        print(f"  [write] {rel}")

    # Make verify + semantic_search executable
    for s in ["scripts/verify.py", "scripts/semantic_search.py"]:
        os.chmod(wiki / s, 0o755)

    # Update manifest
    mp = wiki / "build_manifest.json"
    with open(mp) as f:
        manifest = json.load(f)
    manifest["phase_6"] = {
        "phase": 6,
        "phase_name": "emit_scaffolding",
        "ran_at": datetime.now(timezone.utc).isoformat(),
        "files_written": list(files.keys()),
    }
    manifest["build_completed_at"] = datetime.now(timezone.utc).isoformat()
    tmp = mp.with_suffix(".json.tmp")
    with open(tmp, "w") as f:
        json.dump(manifest, f, indent=2, sort_keys=True, default=str)
    os.replace(tmp, mp)
    print("Phase 6 complete.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
