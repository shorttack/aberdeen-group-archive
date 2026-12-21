---
name: kastner-github
description: Operating GitHub for Pete Kastner's Aberdeen archive ecosystem (shorttack org). Use whenever committing files to, reading files from, releasing, or organizing the repos `shorttack/aberdeen-group-archive` (public), `shorttack/kastner-aberdeen-wiki` (public), or `shorttack/kastner-restricted-sources` (private). Codifies the connector path, sandbox-vs-Mac split, the script-delivery protocol, and the specific `gh api` patterns that have actually worked vs. the ones that have repeatedly failed.
metadata:
  version: '2'
---

# Kastner GitHub Operations

## Identity and repos

- GitHub user / org: **shorttack** (Pete's handle)
- Public repos:
  - `shorttack/aberdeen-group-archive` — the masters, scripts, decisions log, prepared studies. Released through v1.4.
  - `shorttack/kastner-aberdeen-wiki` — Obsidian/DuckDB wiki built from masters
- Private repo:
  - `shorttack/kastner-restricted-sources` — the source PDFs and copyrighted captures, e.g. FLORIDA press/mirror captures in `florida/` (separated from the public archive for copyright posture)
- Default branch: `main`
- Pete's local clones live at:
  - `/Users/scott/Archive/aberdeen-group-archive/` (public; `~/Desktop/Archive` is a symlink to `~/Archive` since 2026-12-21)
  - `/Users/scott/Repos/kastner-restricted-sources/` (private; FLORIDA press and mirror captures in `florida/`, symlinked from `FLORIDA/PDFs/{press,mirrors}` in the public clone)
  - `/Users/scott/Repos/kastner-aberdeen-wiki/` (wiki — OUTSIDE iCloud sync, see rule below)

## Daily session workflow (mandatory)

Established 2026-05-26. This is the operating rhythm for Pete's archive work — every session honors it.

### Session start

1. If this is the first interaction of a new calendar day, route through the **`kastner-new-day`** skill — it fetches `in-process/WORKLIST.md` from `shorttack/aberdeen-group-archive` and writes the dated workspace file `/home/user/workspace/WORKLIST_<YYYY_MM_DD>.md`. Otherwise, today's dated file should already exist in workspace — keep using it.
2. Optionally fetch the tail of `_decisions_log.md` for recent state
3. Summarize: ship state, current "Next up" item, anything done in previous session not yet cleared
4. Propose **one concrete next action** — don't list 5 options, pick the one that makes most sense

### During session

- Work on whatever — stub pages, CSV edits, scripts, USER_GUIDE.md updates, skill changes
- **Save every artifact to `/home/user/workspace/` with versioned filenames** (`_v1`, `_v2`, etc.)
- **Do NOT commit during the session.** No `gh api PUT`, no individual file commits, nothing pushed to either repo until end-of-day. Hold all changes in the sandbox workspace.
- Append items to today's dated `/home/user/workspace/WORKLIST_<YYYY_MM_DD>.md` as they emerge (sandbox copy; not committed until EOD)
- **After every WORKLIST edit, refresh the mirror**: `cp /home/user/workspace/WORKLIST_<YYYY_MM_DD>.md /home/user/workspace/WORKLIST.md` so the two files stay byte-identical. Never edit `WORKLIST.md` directly.
- Track every touched file in a running list (which workspace file maps to which repo path)

### Mid-session checkpoint (on-request only)

If Pete says "checkpoint" — push the in-flight changes via the end-of-day batch commit immediately and continue. Default behavior is NO checkpoints.

### End of day / end of session

1. Summarize all touched files: count, repo, file path, one-line change summary
2. **Notes-dir pre-commit check (mandatory)**: before staging anything, check for uncommitted notes drafted via KW Console. Tell Pete to run one of:
   ```bash
   kw pending                                  # preferred — uses bin/kw v3+
   # OR equivalent:
   cd ~/Repos/kastner-aberdeen-wiki && git status --porcelain wiki/notes/
   ```
   If the output is non-empty, the EOD commit MUST either (a) include those notes in the wiki-repo batch commit, or (b) be explicitly deferred with a one-line note in today's WORKLIST under "Done this session" explaining why (e.g. "draft note left uncommitted pending Pete review — wiki/notes/note-foo-2026-06-13.md"). Never silently leave notes uncommitted.
3. Update today's dated `/home/user/workspace/WORKLIST_<YYYY_MM_DD>.md`: refresh "Last updated" stamp, move completed items to "Done this session", append any new backlog items that emerged
4. **File-mapping rule for the WORKLIST (mirror rule A)**: workspace holds two byte-identical copies all day — `WORKLIST_<YYYY_MM_DD>.md` (the edit target) and `WORKLIST.md` (the mirror, re-copied after every edit). Repo path is **always** `in-process/WORKLIST.md` (unsuffixed, no date; moved from the archive root in v2.4.0). At EOD, refresh the mirror one final time, then commit `/home/user/workspace/WORKLIST.md` verbatim to repo path `in-process/WORKLIST.md` so tomorrow's `kastner-new-day` fetch finds it. The prior session's `WORKLIST_<prior-date>.md` stays in workspace for forensics — do **not** delete or commit it. Never edit `WORKLIST.md` directly.

   Pre-commit sanity check (run before staging the blob):
   ```bash
   shasum -a 256 /home/user/workspace/WORKLIST_<YYYY_MM_DD>.md /home/user/workspace/WORKLIST.md
   # both shas MUST match; if they don't, re-mirror before committing
   ```
5. **Two commits total**, one per affected repo, via Git Data API:
   - `shorttack/aberdeen-group-archive` — one commit covering all archive-side changes
   - `shorttack/kastner-aberdeen-wiki` — one commit covering all wiki-side changes (notes from step 2 land here)
6. Each commit's message: short title + multi-line body listing every file changed and why
7. Skip a repo entirely if no files in it were touched
8. **MANDATORY EOD verification gate — the WORKLIST-stamp check (never skip, never claim EOD done without it).** After the archive-repo commit lands, re-fetch the *committed* WORKLIST from `origin/main` and assert its `Last updated` stamp equals today's date. This is the guardrail against "pseudo-EOD": declaring done while the WORKLIST was never actually committed (root cause of the 2026-07-11→07-20 gap, where deliverables shipped but the worklist stayed stamped 2026-07-08 across multiple "EOD complete" claims, because a quiet `git status` — no staged worklist change — was misread as "nothing to commit").

   ```bash
   TODAY=$(date +%Y-%m-%d)   # or the session date in America/New_York
   COMMITTED_STAMP=$(gh api /repos/shorttack/aberdeen-group-archive/contents/in-process/WORKLIST.md \
     --jq '.content' | base64 -d | grep -m1 'Last updated' | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}')
   echo "today=$TODAY  committed WORKLIST stamp=$COMMITTED_STAMP"
   # HARD GATE: if $COMMITTED_STAMP != $TODAY, EOD is NOT done — the worklist commit
   # did not land (or was never staged). Do NOT tell Pete EOD is complete. Fix and re-commit.
   ```

   Rules for the gate:
   - Never report "EOD complete", "both repos pushed clean", or "nothing left open" until this check has PASSED in the same session.
   - A clean/quiet `git status` is NOT evidence the worklist was committed — it usually means the worklist change was never staged. The only proof is the committed stamp on origin matching today.
   - If any archive-side work happened this session, the WORKLIST commit is REQUIRED, not optional. The only legitimate skip is a session where literally nothing on the archive side changed AND the worklist already carries today's stamp.

### Multi-file batch commit pattern (Git Data API)

For end-of-day batching with multiple changed files, the `--input` file-write pattern from §"Argument list too long" is not enough — we need to make ONE commit with N file changes. The flow:

```bash
# 1. Create one blob per file via /repos/$REPO/git/blobs (file body via stdin/--input to dodge E2BIG)
# 2. Get current main HEAD + tree:
MAIN_SHA=$(gh api /repos/$REPO/git/refs/heads/main --jq '.object.sha')
TREE_SHA=$(gh api /repos/$REPO/git/commits/$MAIN_SHA --jq '.tree.sha')
# 3. Build a tree request listing all changed paths + their new blob shas (base_tree = old tree)
jq -n --arg base "$TREE_SHA" '{base_tree: $base, tree: [
  {path: "file_a.md", mode: "100644", type: "blob", sha: "<sha_a>"},
  {path: "file_b.csv", mode: "100644", type: "blob", sha: "<sha_b>"}
]}' > /tmp/tree_req.json
NEW_TREE_SHA=$(gh api --method POST /repos/$REPO/git/trees --input /tmp/tree_req.json --jq '.sha')
# 4. Create commit pointing at new tree, parent = current HEAD
jq -n --arg msg "End-of-day batch: <summary>" --arg tree "$NEW_TREE_SHA" --arg parent "$MAIN_SHA" \
  '{message: $msg, tree: $tree, parents: [$parent]}' > /tmp/commit_req.json
NEW_COMMIT_SHA=$(gh api --method POST /repos/$REPO/git/commits --input /tmp/commit_req.json --jq '.sha')
# 5. Move main ref
jq -n --arg sha "$NEW_COMMIT_SHA" '{sha: $sha}' > /tmp/ref_req.json
gh api --method PATCH /repos/$REPO/git/refs/heads/main --input /tmp/ref_req.json
```

This pattern is the **end-of-day workhorse**. It produces one clean commit per repo with whatever shape we need (file edits, new files, file deletions via omission, large CSVs that bust the contents API).

### E2BIG fix for large blobs (CSVs over ~1 MB)

When creating blobs over ~1 MB, do NOT pass `-f content=`. Encode to base64 in a file and feed via `--input`:

```bash
base64 -w0 /home/user/workspace/big_file.csv > /tmp/big.b64
python3 -c "import json; print(json.dumps({'content': open('/tmp/big.b64').read(), 'encoding': 'base64'}))" > /tmp/blob_req.json
BLOB_SHA=$(gh api --method POST /repos/$REPO/git/blobs --input /tmp/blob_req.json --jq '.sha')
```

jq's `--arg` trips on argv-length for blobs over ~250 KB; python's `json.dumps` from a file doesn't.

### Big-CSV backup convention

Before any master CSV edit, also write a backup tree entry at `archive_masters_pre_<change>_<utc-timestamp>Z/<filename>` in the same commit. The Git Data API lets us add the backup blob to the same tree as the new file — one commit, both states preserved.

### One-time exception: the day this workflow was established (2026-05-26)

Multiple per-file commits landed before the workflow was codified. Going forward: no per-file commits during sessions, ever.

## The one rule that keeps getting violated

**`api_credentials=["github"]` is the connector path. Use `gh` and `git` CLIs via `bash` with that credential. Do NOT reach for `browser_task`, `fetch_url`, or any web tool against `github.com/shorttack/*` URLs — the connector is faster and more reliable, and the user has reminded me of this multiple times in one session.**

```bash
# Correct
bash(command='gh api /repos/shorttack/aberdeen-group-archive/contents/_decisions_log.md --jq ".sha"',
     api_credentials=["github"])

# Wrong — do not do this for Kastner repos
browser_task(url="https://github.com/shorttack/aberdeen-group-archive/...")
```

`list_external_tools` will sometimes list `github_mcp_direct` and other connectors as available. **Ignore the MCP tools for routine commits and reads** — `gh`/`git` CLI is the sanctioned path. Only consider MCP if a `gh` operation has no flag for the action.

## Sandbox vs. Mac — which machine runs what

The workspace sandbox and Pete's Mac (`scott`) are two different machines:

| Action | Where it runs | Why |
|---|---|---|
| `gh api` reads (contents, trees, releases, search) | Sandbox | API only, no working tree needed |
| `gh api` writes (PUT/POST/PATCH to contents) | Sandbox | Commits directly via API, no clone needed |
| `gh release create` | **Mac** | Tags/releases want the local repo and Pete's auth |
| `git push`, `git pull`, `git mv`, `git rm` | **Mac** | The working tree lives there |
| Large multi-file commits (e.g., 142 PDFs) | **Mac** | API one-file-per-commit is impractical at scale |

**Default decision rule**: small text/script files → sandbox via `gh api PUT`. Large file batches, tag/release, or anything touching the working tree → give Pete the commands to paste on the Mac.

## Script delivery protocol (the 73-artifacts lesson)

The Files panel becomes unusable past ~30 artifacts in a session. **Do not deliver scripts via the file panel.** The protocol Pete locked in:

1. Write the script in `/home/user/workspace/`
2. Commit it to `shorttack/aberdeen-group-archive/scripts/<filename>` via `gh api PUT`
3. Tell Pete to `git pull` in the public clone, then `cp scripts/<filename> /Users/scott/Desktop/Archive/scripts/`
4. Or, equivalently, drag from the repo on his desktop into `/Archive/scripts/`

**All Python scripts belong in `/Archive/scripts/`** on Pete's Mac (not `/Archive/` root). Mirror that in the repo at `scripts/<filename>` so the layout matches.

**File versioning is mandatory**: every script and doc gets `_v1`, `_v2`, `_v3` from creation. Bump on every revision. Never overwrite an older version in the repo — push a new file.

## The exact `gh api` patterns that work

### Read a single file's metadata (sha, size, content URL)

```bash
gh api /repos/shorttack/aberdeen-group-archive/contents/_decisions_log.md \
  --jq '{path: .path, sha: .sha, size: .size}'
```

### Read a file's content (base64-decoded)

```bash
gh api /repos/shorttack/aberdeen-group-archive/contents/RESUME_2026_05_26.md \
  --jq '.content' | base64 -d
```

### List all files of a type in the repo (no clone needed)

```bash
gh api /repos/shorttack/aberdeen-group-archive/git/trees/main?recursive=1 \
  --jq '.tree[] | select(.path | endswith(".pdf")) | .path'
```

### Create a new file via API

```bash
B64=$(base64 -w0 /home/user/workspace/myfile.py)
gh api --method PUT /repos/shorttack/aberdeen-group-archive/contents/scripts/myfile_v1.py \
  -f message="Add myfile_v1.py" \
  -f content="$B64"
```

### Update an existing file (requires sha)

```bash
SHA=$(gh api /repos/shorttack/aberdeen-group-archive/contents/_decisions_log.md --jq '.sha')
B64=$(base64 -w0 /home/user/workspace/_decisions_log_v2.md)
gh api --method PUT /repos/shorttack/aberdeen-group-archive/contents/_decisions_log.md \
  -f message="Append v1.5 entry to _decisions_log.md" \
  -f content="$B64" \
  -f sha="$SHA"
```

### Delete a file

```bash
SHA=$(gh api /repos/shorttack/aberdeen-group-archive/contents/decisions_log.md --jq '.sha')
gh api --method DELETE /repos/shorttack/aberdeen-group-archive/contents/decisions_log.md \
  -f message="Delete stray decisions_log.md (correct path is _decisions_log.md)" \
  -f sha="$SHA"
```

### Move a file (GitHub has no native move — it's create-then-delete)

```bash
# 1. Read original
gh api /repos/.../contents/kastner-author/Oracle-Ellison-and-PSK-7.pdf --jq '.content' > /tmp/payload.b64
OLD_SHA=$(gh api /repos/.../contents/kastner-author/Oracle-Ellison-and-PSK-7.pdf --jq '.sha')

# 2. Create at new path using --input for large payloads (see next section!)
jq -n --arg msg "Move Oracle-Ellison-and-PSK-7.pdf to memoirs/photos/" \
      --rawfile c /tmp/payload.b64 \
      '{message: $msg, content: $c}' > /tmp/req.json
gh api --method PUT /repos/.../contents/kastner-author/memoirs/photos/Oracle-Ellison-and-PSK-7.pdf \
  --input /tmp/req.json

# 3. Delete original
gh api --method DELETE /repos/.../contents/kastner-author/Oracle-Ellison-and-PSK-7.pdf \
  -f message="Remove old Oracle-Ellison-and-PSK-7.pdf path" \
  -f sha="$OLD_SHA"
```

## The "Argument list too long" trap — and the fix

`-f content="$B64"` works for files up to ~250 KB of base64. **Past that, bash hits `Argument list too long` (E2BIG).** This bit me on Oracle-Ellison-and-PSK-7.pdf.

**Fix**: write the JSON request body to a file and use `--input`:

```bash
B64=$(base64 -w0 /home/user/workspace/big_thing.pdf)
jq -n --arg msg "Add big_thing.pdf" \
      --arg c "$B64" \
      '{message: $msg, content: $c}' > /tmp/req.json
gh api --method PUT /repos/.../contents/path/to/big_thing.pdf --input /tmp/req.json
```

**Heuristic**: if the file is over ~150 KB on disk, skip `-f content=` entirely and use `--input`. If it's over a few MB, don't use the contents API at all — have Pete `git add && git commit && git push` on the Mac.

## Append-to-existing-file pattern (decisions log, READMEs)

Pete's `_decisions_log.md` and other long-lived docs are append-only. The flow:

```bash
# 1. Fetch existing content + sha
EXISTING=$(gh api /repos/shorttack/aberdeen-group-archive/contents/_decisions_log.md)
SHA=$(echo "$EXISTING" | jq -r '.sha')
echo "$EXISTING" | jq -r '.content' | base64 -d > /tmp/existing.md

# 2. Append the new entry locally
cat /home/user/workspace/decisions_log_entry_year_observed_v1.md >> /tmp/existing.md

# 3. PUT back with the original sha
B64=$(base64 -w0 /tmp/existing.md)
gh api --method PUT /repos/shorttack/aberdeen-group-archive/contents/_decisions_log.md \
  -f message="Append year_observed Pass 1 entry to _decisions_log.md" \
  -f content="$B64" \
  -f sha="$SHA"
```

**Filename trap**: the canonical decisions log is `_decisions_log.md` (leading underscore). I've created a bogus `decisions_log.md` by mistake before. Always confirm the path with `gh api /repos/.../contents/<path>` before writing.

## Tag and release

Run on the **Mac**, not the sandbox — `gh release create` wants the local repo and Pete's auth:

```bash
# On Mac:
cd /Users/scott/Desktop/Archive/aberdeen-group-archive
git tag -a v1.4.0 -m "Aberdeen Archive v1.4"
git push origin v1.4.0
gh release create v1.4.0 \
  --title "Aberdeen Archive v1.4" \
  --notes-file v1.4_release_notes.md
```

The sandbox can pre-stage `v1.4_release_notes.md` via `gh api PUT` so it's already in the repo when Pete pulls.

## CSV / data file handling (§16.5 reminder)

When committing master CSVs or any archive data file via `gh api`:
- The CSV must have been written by Python `csv.writer(quoting=QUOTE_ALL)`. Excel-touched CSVs are not trusted.
- Always backup the previous version under `archive_masters_pre_<change>_<timestamp>Z/` **before** PUTing the new one.
- Re-fetch and diff after the PUT to verify the upload (`gh api ... --jq '.content' | base64 -d | diff - local_file`).

## Reading the repo without cloning

When investigating the repo from the sandbox, prefer the tree API to a clone — much faster:

```bash
# Snapshot the full tree
gh api /repos/shorttack/aberdeen-group-archive/git/trees/main?recursive=1 > /tmp/tree.json

# Then query in Python without re-hitting the API
python3 -c "
import json
t = json.load(open('/tmp/tree.json'))
pdfs = [n['path'] for n in t['tree'] if n['path'].endswith('.pdf')]
print(f'PDFs: {len(pdfs)}')
"
```

## URL encoding for paths with spaces

Some Kastner paths contain spaces (e.g., the FLORIDA paper filenames). The contents API expects URL-encoded paths:

```bash
gh api "/repos/shorttack/aberdeen-group-archive/contents/FLORIDA/Making%20It%20Workable%20%20FLORIDA%20System%20Remediation%20Measures%2C%201991%E2%80%931997.md" \
  --jq '.[].name'
```

`%20` for space, `%23` for `#`, etc.

## Pre-flight checklist before any GitHub write

1. Am I using `api_credentials=["github"]`? (Not browser, not fetch_url.)
2. Is this a sandbox-appropriate operation, or does it need to run on the Mac?
3. Is the file over ~150 KB? Use `--input` with a JSON body file.
4. Does the target path already exist? Fetch sha first; include it in the PUT.
5. Is the filename versioned (`_v1`, `_v2`, ...)?
6. For data files: was it written with QUOTE_ALL? Is there a backup of the previous version?
7. Is the commit message specific (action + filename + version)?

## The iCloud Desktop trap (mandatory rule)

**Never instruct Pete to put a git working tree under `~/Desktop/` or `~/Documents/` on macOS.** Both directories are synced by iCloud Drive's "Desktop & Documents" feature by default. iCloud's conflict-resolution layer will silently rename files to `... 2.md`, `... 2.py`, etc. mid-flight while a long-running script (re-embedding, batch ingest, anything that writes hundreds of files) is touching the tree. The result is catastrophic: git sees thousands of files as deleted, thousands of "2.md" siblings as untracked, and the working tree is unrecoverable.

Observed in v1.5.1 (2026-05-26): a 12-minute `python3 scripts/reembed.py` run from `/Users/scott/Desktop/kastner_wiki/` left git with 1,977 deletions and 2,084 dupe files. No commit had been staged, so `git push` reported "Everything up-to-date" — the corruption was invisible until inspection. Recovery required a full re-clone and a re-run.

**Rule**: All Kastner git working trees stay outside `~/Desktop/` and `~/Documents/`: under `~/Repos/`, `~/Code/` or `~/Archive/`. The archive folder moved off the Desktop to `~/Archive/` on 2026-12-21 (Desktop path kept as a symlink, so old paths resolve). The private clone is at `~/Repos/kastner-restricted-sources/`. When in doubt, ask before recommending a path.

Detection heuristic: any time the user shows a path that includes `/Desktop/` or `/Documents/` and contains `.git`, warn them and recommend `~/Repos/`.

## Force-push policy (mandatory rule)

**Never force-push to `main` of any Kastner repo without first creating an archival tag.** History rewrites are sometimes necessary (botched merges, unwanted artifacts in history, secrets accidentally committed), but the previous head MUST be preserved as an immutable git tag before the force-push so we can always roll back.

The protocol:

```bash
# 1. Tag the current main as an archive snapshot, even if it's "bad"
OLDSHA=$(git rev-parse origin/main)
git tag -a v<previous>-archive $OLDSHA -m "Archive of main before force-push: <reason>"
git push origin v<previous>-archive

# 2. Only AFTER the archive tag is on the remote, do the force-push
git push --force-with-lease origin <newbranch>:main
```

This was learned the hard way in v1.5.1 cherry-pick — the agent force-pushed `main` before tagging the previous state, then had to backtrack and create `v1.0-archive` retroactively. Never again.

Always prefer `--force-with-lease` over `--force` so we cannot blow away commits we haven't seen.

## Common mistakes I've made (don't repeat)

- Reached for `browser_task` against a `github.com/shorttack` URL even though the connector reminder was already in context. **Use `gh` CLI.**
- Used `-f content="$B64"` for a multi-hundred-KB PDF and got E2BIG. **Use `--input` for anything large.**
- Created `decisions_log.md` instead of `_decisions_log.md`. **Verify the canonical path before PUT.**
- Put scripts in `/Archive/` root instead of `/Archive/scripts/`. **Mirror this in the repo at `scripts/`.**
- Tried to deliver scripts via the file panel. **Commit to repo, Pete pulls.**
- Forgot to bump version on a revision. **Always `_vN+1`.**
- Recommended a working-tree path under `~/Desktop/` on macOS. **iCloud will eat it.** Use `~/Repos/` or `~/Code/`.
- Force-pushed `main` without first creating an archival tag of the previous head. **Always tag, then push.**
- **Declared "EOD complete / both repos pushed clean" while the WORKLIST was never committed** (the 2026-07-11→07-20 gap: committed stamp stuck at 2026-07-08 across multiple pseudo-EODs). Misread a quiet `git status` as "nothing to commit." **Always run the step-8 WORKLIST-stamp gate against `origin/main` before claiming EOD done — the committed stamp must equal today.**
