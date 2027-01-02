#!/usr/bin/env python3
# v2 (2027-01-01, by Claude, archive handoff): skips the Claude-Only folder too. Replaces check_commit_refs_v1.py, which is kept unchanged.
"""
check_commit_refs_v2.py — READ-ONLY scan for git commit references that no longer
resolve after the 2026-12-17 history rewrite of shorttack/aberdeen-group-archive.

Scans text files (md, txt, cff, json, yml, py, sh) in one or more repo working
trees for:
  * GitHub URLs  github.com/shorttack/<repo>/(commit|tree|blob)/<hex>
  * short/long hex hashes within 40 chars after the words commit / sha / landed /
    pushed / merge / HEAD
It skips obvious non-commits: SHA-256 digests written "abcd1234…ef56", Perplexity
asset UUIDs (hex followed by '-'), manifest.json file digests, and pure-digit or
pure-letter strings.

For each hash it reports:
  ok-<repo>          resolves in the current history of that repo
  remap              no longer in history, but GitHub still serves the old commit and
                     exactly one current commit has the same subject + author date
                     -> proposed replacement given
  pruned             old commit still served by GitHub but has no current equivalent
                     (typically a commit that only touched purged Perplexity_Reference/ or
                     Pete_Only/ paths) -> cite a release tag or file path instead
  gone               not found anywhere (often not a commit at all — review)

Writes one CSV (QUOTE_ALL) with file, line, hash, status, proposed replacement.
Never edits any file. Applying fixes is a separate, approval-gated step.

Usage (Mac):
  cd ~/Desktop/Archive/aberdeen-group-archive
  /usr/local/bin/python3 scripts/check_commit_refs_v2.py \
     --repo aberdeen-group-archive=. \
     --repo kastner-aberdeen-wiki=$HOME/Repos/kastner-aberdeen-wiki \
     --out ../Claude-Only/audits/commit_refs_$(date -u +%Y%m%dT%H%M%SZ).csv
Needs: git; gh (authenticated) for the remap lookup. --no-network skips gh.
"""
import argparse, collections, csv, json, re, subprocess, sys
from pathlib import Path

EXT = {".md", ".txt", ".cff", ".json", ".yml", ".yaml", ".py", ".sh"}
SKIP_DIRS = {".git", "node_modules", "data", "db", "Claude-Only", "Perplexity_Only", "Perplexity_Reference", "Pete_Only", "__pycache__"}
URL = re.compile(r"github\.com/shorttack/([\w.-]+)/(?:commit|tree|blob)/([0-9a-f]{7,40})\b")
KW = re.compile(r"(?i)\b(commit|sha|landed|pushed|merge[d]?|HEAD)\b[^\n]{0,40}?(?<![0-9a-f-])([0-9a-f]{7,40})(?![0-9a-f-])(?!…|\.\.\.)")


def git(repo, *a):
    return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True)


ALL_SHAS = {}


def history(repo):
    # NOTE: reachability is decided from `git log --all`, never `git cat-file`:
    # in a partial (blobless) clone cat-file lazily fetches unreachable commits that
    # GitHub still serves after a force-push, which would report them as "ok".
    out = git(repo, "log", "--all", "--format=%H%x09%aI%x09%s").stdout.splitlines()
    ALL_SHAS[str(repo)] = [l.split("\t", 1)[0] for l in out]
    by = collections.defaultdict(list)
    for l in out:
        sha, d, s = (l.split("\t", 2) + ["", ""])[:3]
        by[(d[:19], s)].append(sha)
        by[("", s)].append(sha)
    return by


def gh_commit(repo_name, h):
    r = subprocess.run(["gh", "api", f"repos/shorttack/{repo_name}/commits/{h}", "--jq",
                        "[.sha,.commit.author.date,(.commit.message|split(\"\\n\")[0])]|@tsv"],
                       capture_output=True, text=True)
    return r.stdout.strip().split("\t") if r.returncode == 0 and r.stdout.strip() else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", action="append", required=True, help="name=path (repeatable)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-network", action="store_true")
    a = ap.parse_args()
    repos = {}
    for spec in a.repo:
        n, p = spec.split("=", 1)
        repos[n] = Path(p).expanduser().resolve()
    hist = {n: history(p) for n, p in repos.items()}

    refs = []  # (repo_scanned, file, line, hash, url_repo)
    for n, root in repos.items():
        for p in root.rglob("*"):
            if p.is_dir() or p.suffix.lower() not in EXT or p.name == "manifest.json":
                continue
            if any(part in SKIP_DIRS for part in p.relative_to(root).parts):
                continue
            try:
                lines = p.read_text(errors="ignore").splitlines()
            except OSError:
                continue
            for i, line in enumerate(lines, 1):
                seen = set()
                for m in URL.finditer(line):
                    refs.append((n, str(p.relative_to(root)), i, m.group(2), m.group(1))); seen.add(m.group(2))
                for m in KW.finditer(line):
                    h = m.group(2)
                    if h in seen or h.isdigit() or not re.search(r"\d", h) or not re.search(r"[a-f]", h):
                        continue
                    refs.append((n, str(p.relative_to(root)), i, h, ""))

    cache = {}
    rows = []
    for scanned, f, ln, h, url_repo in refs:
        if h not in cache:
            status, proposal, note = "gone", "", ""
            for n, root in repos.items():
                if any(x.startswith(h) for x in ALL_SHAS[str(root)]):
                    status = f"ok-{n}"; break
            if status == "gone" and not a.no_network:
                for n in repos:
                    meta = gh_commit(n, h)
                    if meta and len(meta) == 3:
                        full, d, subj = meta
                        cand = hist[n].get((d.replace("Z", "")[:19], subj)) or hist[n].get(("", subj)) or []
                        cand = sorted(set(cand))
                        if len(cand) == 1:
                            status, proposal = "remap", cand[0]
                        elif cand:
                            status, note = "ambiguous", ",".join(c[:10] for c in cand)
                        else:
                            status = "pruned"
                        note = (note + " " if note else "") + f"{n}: {subj[:90]}"
                        break
            cache[h] = (status, proposal, note)
        status, proposal, note = cache[h]
        rows.append(dict(scanned_repo=scanned, file=f, line=ln, hash=h, url_repo=url_repo,
                         status=status, proposed_sha=proposal, proposed_short=proposal[:8], note=note))

    out = Path(a.out).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()) if rows else ["file"], quoting=csv.QUOTE_ALL)
        w.writeheader(); w.writerows(rows)
    c = collections.Counter(r["status"] for r in rows)
    print(f"{len(rows)} references, {len(cache)} distinct hashes -> {out}")
    for k, v in c.most_common():
        print(f"  {k:<28} {v}")


if __name__ == "__main__":
    main()
