# EOD Checklist & Manual Fallback

Version 2 (2027-01-01): `eod_v2.sh`; the private-path check also looks for `Claude-Only`.

Read this when the user wants the human-facing pre-flight, or prefers to run the
git steps by hand instead of `scripts/eod_v2.sh`.

## Pre-flight (before running eod_v2.sh)

1. Notes-dir check (kastner-github rule): `git -C ~/Repos/kastner-aberdeen-wiki status --porcelain wiki/notes/` — if non-empty, those notes ride in the wiki commit or get a one-line deferral note in WORKLIST.
2. WORKLIST refreshed for today (mirror rule A: `WORKLIST_<date>.md` and `WORKLIST.md` byte-identical; repo path is always `in-process/WORKLIST.md`).
3. If releasing: `releases/RELEASE_NOTES_v<VERSION>.md` exists in the archive repo.

## Flag reference

| flag | effect |
|---|---|
| (none) | dry-run — prints the plan, writes nothing |
| `--commit` | execute commit + push for the in-scope repo(s) |
| `--release X.Y.Z` | bump `.zenodo.json`+`CITATION.cff`, tag `vX.Y.Z`, `gh release create` (archive only; fires Zenodo) |
| `--archive-only` / `--wiki-only` | limit scope to one repo |
| `--msg-archive FILE` / `--msg-wiki FILE` | custom commit-message file per repo |
| `--no-verify` | skip the remote self-verification pass |

## Manual fallback (if the script can't run)

Run on the Mac. Archive first, then wiki.

```bash
# --- ARCHIVE ---
cd ~/Desktop/Archive/aberdeen-group-archive
git pull --ff-only origin main            # HALT & reconcile if this refuses
# (release only) bump .zenodo.json + CITATION.cff version/date by hand, then:
git add -A
git commit -F commit_msg_archive.txt      # or -m "EOD <date>: ..."
git push origin main

# (release only)
git tag -a vX.Y.Z -m "Aberdeen Archive vX.Y.Z"
git push origin vX.Y.Z
gh release create vX.Y.Z --title "Aberdeen Archive vX.Y.Z" --notes-file releases/RELEASE_NOTES_vX.Y.Z.md

# --- WIKI ---
cd ~/Repos/kastner-aberdeen-wiki
git pull --ff-only origin main
git add -A && git commit -F commit_msg_wiki.txt && git push origin main
```

## Remote verification (do this, not working-copy checks)

```bash
# committed README clean of banned phrases?
gh api /repos/shorttack/aberdeen-group-archive/contents/README.md --jq '.content' \
  | base64 --decode | grep -ciE 'confabulat|silent.loss|did not survive|partial scoring|perplexity computer|_decisions_log|data-hygiene'
# private paths gone from the tree?
gh api '/repos/shorttack/aberdeen-group-archive/git/trees/main?recursive=1' --jq '.tree[].path' \
  | grep -icE 'Claude-Only|Perplexity_Only|Perplexity_Reference|_decisions_log'
# zenodo metadata version matches the release?
gh api /repos/shorttack/aberdeen-group-archive/contents/.zenodo.json --jq '.content' \
  | base64 --decode | python3 -c 'import json,sys;print(json.load(sys.stdin)["version"])'
```

All three should return `0`, `0`, and your release version, respectively.

## The "Bypassed rule violations" message is NOT an error

Pushes to `main` print `remote: Bypassed rule violations for refs/heads/main:
Changes must be made through a pull request.` The push succeeded if
`git log origin/main` shows the new SHA. Documented in kastner-github.

## Zenodo notes

- A GitHub release fires the Zenodo webhook and mints a NEW versioned DOI.
- Published records are immutable metadata-wise except via the Zenodo UI. If a
  record ships stale, fix-forward with a new version — never expect a silent edit.
- The wiki repo has its own Zenodo series; a docs-only wiki change does not need a
  Zenodo release unless Pete wants a snapshot.
