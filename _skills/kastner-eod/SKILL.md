---
name: kastner-eod
description: "Low-cost end-of-day close-out for Pete Kastner's Aberdeen archive (shorttack repos). Use when the user says 'end of day', 'EOD', 'close out the day', 'ship it', 'do the EOD', or asks to commit/tag/release the archive or wiki at session end. Emits ONE self-verifying Mac-side script (scripts/eod_v2.sh) that pulls-first, bumps Zenodo/citation metadata as part of any release, commits + pushes both repos, cuts a tagged GitHub release that fires the Zenodo webhook, and verifies the result against the remote — so the agent does NOT round-trip step-by-step through the bridge. Companion to kastner-new-day (session start) and kastner-github (commit mechanics)."
license: MIT
metadata:
  author: computer
  version: '1.2'
---

# Kastner EOD (End of Day)

> **Who runs this.** Since January 1, 2027, Claude runs the archive, working directly on Pete's Mac. This skill was first written for Perplexity. Where an older passage still says `pc bash -- '...'`, run the command itself; for `pc push` or `pc pull`, copy the file; "sandbox", "workspace" and "bridge" all mean this Mac. Work files go in `~/Archive/Claude-Only/work/`, backups in `~/Archive/Claude-Only/backups/`. `~/Archive/Perplexity_Only/` holds older material: read it, do not add to it. What needs Pete's approval has not changed.

## When to Use This Skill

Load when the user wants to close out a working session on the Aberdeen archive:
"end of day", "EOD", "close out", "ship it", "do the EOD", "commit and release".

Companions: `kastner-new-day` (session start), `kastner-github` (commit/release
mechanics and the sandbox-vs-Mac split), `kastner-archive-pipeline` (rebuilds).

## Why this skill exists (cost)

A routine EOD should be cheap. Past EODs got expensive because the agent verified
every step through `pc bash` round-trips and pulled large files (README, 100KB+
WORKLIST, masters) into context repeatedly, and because rework (divergence
recovery, stale metadata, an un-committed README) piled on. This skill collapses
EOD into **one self-verifying script the user runs on their Mac**. The agent's job
is to prepare the commit-message / release-notes files and hand over the script —
NOT to re-check each git step.

## The golden rule (this is the cost lever)

**Do not verify EOD step-by-step through the bridge. Hand over `scripts/eod_v2.sh`
and let it self-report PASS/FAIL.** Only inspect specific `[FAIL]` lines the
script prints. Never pull README/WORKLIST/masters into agent context just to
"confirm" — the script's remote-verify pass already does that on the Mac.

## Instructions

1. **Copy the script to the Mac** (once, or when it changes):
   deliver `scripts/eod_v2.sh` to `~/Desktop/Archive/scripts/eod_v2.sh` via the
   `kastner-github` script-delivery protocol (commit to `scripts/` → user pulls),
   or push it directly. Do not paste its contents into chat repeatedly.

   **Before this, if the wiki changed:** new studies need more than Phases 1, 2, 4, 5 and 6. Run `scripts/refresh_wiki_pages_v8.py`
   and give `--resummarize` the new studies and the companies and technologies they change. Then run
   `scripts/check_wiki_summaries_v1.py --out FILE --pages ...` on those pages and correct what it flags. Look for a dropped
   "probably" yourself: the check misses it. When many studies have been added since the last full Phase 3, run one overnight.
2. **Prepare inputs the script needs** (cheap, one-time per EOD):
   - Commit-message files if you want custom messages:
     `~/Desktop/Archive/aberdeen-group-archive/commit_msg_*.txt` and/or the wiki's.
     The script auto-generates a default message if none is given.
   - For a **release**: create `releases/RELEASE_NOTES_v<VERSION>.md` in the archive
     repo first. The script bumps `.zenodo.json` + `CITATION.cff` automatically.

3. **Hand the user the run commands** (they run on the Mac):
   ```bash
   # dry-run first — prints the plan, writes nothing
   bash ~/Desktop/Archive/scripts/eod_v2.sh

   # execute: commit + push both repos
   bash ~/Desktop/Archive/scripts/eod_v2.sh --commit

   # execute + cut a release (bumps metadata, tags, gh release, fires Zenodo)
   bash ~/Desktop/Archive/scripts/eod_v2.sh --commit --release 2.1.3
   ```

4. **Read the script's own output.** It ends with `✅ REMOTE VERIFY PASS` or
   `❌ REMOTE VERIFY FAIL` + specific `[FAIL]` lines. Only act on failures.

5. **Scratch cleanup.** The script excludes `commit_msg_*.txt` and `*.patch` from
   commits and prints the `rm` line to remove them. Remind the user; the bridge
   often cannot delete files itself.

## What the script does (so you can explain it)

- **Pull-first, `--ff-only`.** Catches the "another Comet session advanced
  origin/main" divergence BEFORE committing, and halts that repo cleanly instead
  of creating a tangled merge. (This was the root of a costly recovery once.)
- **Release metadata bump is mandatory and automatic.** Any `--release` updates
  `.zenodo.json` (version, neutralizes legacy wording) and `CITATION.cff`
  (version, date). This prevents the stale-Zenodo-record failure where a release
  published old counts and self-critical wording the README had already dropped.
- **Commit → push** both repos (or `--archive-only` / `--wiki-only`).
- **Tag → `gh release create`** on the archive, which fires the Zenodo webhook.
- **Remote self-verify** (reads `origin/main` via `gh`, not the working copy):
  - archive README has 0 banned phrases (`confabulat|silent.loss|did not
    survive|partial scoring|perplexity computer|_decisions_log|data-hygiene`)
  - `Claude-Only/`, `Perplexity_Only/`, `Perplexity_Reference/` and `_decisions_log.md` are absent from the remote tree
  - `.zenodo.json` version matches the release
  - wiki `SETUP.md` / `USER_GUIDE.md` have 0 `perplexity|sonar` brand refs

## Hard-won rules baked in (do not regress)

- **Verify the COMMITTED file on the remote, never the working copy.** A README
  reframe once sat clean in the working tree but was never committed — the public
  repo still showed the old text. The script greps `origin/main` via `gh`.
- **Metadata is part of every release.** `.zenodo.json` + `CITATION.cff` bump
  before the tag, always. A published Zenodo record cannot be silently rewritten;
  fix-forward with a new version if one slips.
- **No history rewrite.** Pete's standing rule. EOD never force-pushes or rewrites
  published history; stale tags are superseded, not retagged, unless Pete asks.
- **Who commits.** Claude can run the script on this Mac, but `--commit` only when
  Pete has said to publish. `--release` needs its own yes.
- **The dry run does not list new files.** Check them with `git status --short -uall`.
- **Interpreter pin.** The script auto-selects a python3 that imports
  pandas+pyarrow+duckdb (Homebrew's python3 has silently lacked pyarrow before).

## References

- `references/eod-checklist.md` — the human-facing pre-flight + what each script
  flag does, and the manual fallback commands if the user prefers to run git by
  hand instead of the script.
