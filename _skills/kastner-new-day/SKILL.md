---
name: kastner-new-day
description: "On-call only. Start a date-stamped WORKLIST for a new session on Pete Kastner's Aberdeen archive by copying the prior committed WORKLIST verbatim and updating only the session-state sections. Load ONLY when the user explicitly says 'run kastner-new-day', 'kastner new day skill', or 'start a new-day worklist' — do NOT auto-trigger on generic phrases like 'new day', 'good morning', or 'pick up where we left off'."
metadata:
  author: pete-kastner
  version: '1.1'

---

# Kastner New Day

## When to Use This Skill

Activate at the very start of a new day's session on Pete's Aberdeen archive when:

- Pete signals a new session ("new day", "let's start today's work", "good morning")
- Pete asks to "pick up where we left off" after a multi-hour or overnight gap
- The first session-start interaction of a calendar day touches `aberdeen-group-archive`, `kastner-aberdeen-wiki`, or any masters CSV under `~/Desktop/Archive/archive_masters/`
- The previous session ended with an EOD batch commit and a fresh session is beginning

**Do not activate when:**

- Mid-session WORKLIST edits during ongoing work — those are routine `edit` tool changes on the active file
- A session that began earlier the same day is being resumed after a short break — keep using the same dated file
- The previous session never committed an EOD batch — the prior session's working file is still authoritative; do not create a new dated copy until the prior session has been closed out (otherwise you fork the worklist)

## Why This Skill Exists

Pete's archive work runs in multi-day sessions. The WORKLIST holds all open backlog (v1.6, v1.7, v1.8+ candidates, maintenance items, deferred work). Losing carryover items is the highest-cost mistake possible — those items represent weeks of accumulated planning.

A date-stamped filename per day:

- Avoids integer-version collisions (`WORKLIST_v1.md`, `WORKLIST_v2.md` etc. become ambiguous across resets)
- Makes provenance obvious — file timestamp matches filename
- Preserves a clean per-session forensic trail for the forever-archive principle
- Matches the existing decisions-log filename convention (`decisions_log_entry_YYYY_MM_DD_*.md`)

## The Procedure

### Step 1: Confirm the trigger fires

Before doing anything, verify:

1. The previous session ended with an EOD batch commit (the file `in-process/WORKLIST.md` exists on `origin/main` of `shorttack/aberdeen-group-archive` and matches the most recently committed worklist)
2. Today's date in the user's timezone (America/New_York) — fetch the current time from context, format as `YYYY_MM_DD`
3. No file matching `WORKLIST_<today>.md` already exists in `/home/user/workspace/` (if it does, today's session has already been started — keep using that file, do not overwrite)

If any of these checks fail, stop and ask Pete for clarification. Never proceed on assumption.

### Step 2: Read the committed canonical WORKLIST and create the workspace mirror pair

The single source of truth is the file at the root of `shorttack/aberdeen-group-archive`:

```bash
gh api /repos/shorttack/aberdeen-group-archive/contents/in-process/WORKLIST.md \
  --jq '.content' | base64 -d > /home/user/workspace/WORKLIST_<YYYY_MM_DD>.md

# Mirror rule (A): also write the undated copy. Both files are byte-identical.
cp /home/user/workspace/WORKLIST_<YYYY_MM_DD>.md /home/user/workspace/WORKLIST.md
```

This guarantees the new dated file starts as a byte-exact copy of the last committed state, and the undated `WORKLIST.md` mirror is in place from the moment the dated file exists. Never copy from a stale workspace file (`WORKLIST_v1.md`, etc.) — those can drift.

**Workspace mirror rule (A) — enforced throughout the day:** workspace holds **two** copies of the active worklist: `WORKLIST_<YYYY_MM_DD>.md` (the canonical edit target) and `WORKLIST.md` (an identical mirror). All edits go to the dated file. The mirror is re-copied from the dated file after **every** edit. Never edit `WORKLIST.md` directly.

Use `api_credentials=["github"]` for the fetch. Do not use `browser_task` or `fetch_url` against github.com per `kastner-github` skill.

### Step 3: Audit the carryover inventory

Before editing, enumerate every section header and every open `- [ ]` item. The agent must be able to recite back:

- Count of `## ` section headers
- Count of `- [ ]` open items
- Count of `- [x]` completed items
- All section names (e.g., "Next up", "v1.6 candidates", "v1.7 candidates", "v1.8+ / strategic", "Maintenance / hygiene", "Not on the list / explicitly deferred", "Done this session")

This audit is the safety net. If the post-edit file has a different count of open items than the pre-edit file (minus any items legitimately closed in the prior session), something was lost — halt and investigate.

### Step 4: Update only the session-state sections

Edit only these sections; preserve all other content **byte-for-byte verbatim**:

1. **`**Last updated:**` header line** — set to today's date in `YYYY-MM-DD <AM|PM>` format, followed by a one-sentence description of today's session focus in parentheses. Example: `**Last updated:** 2026-05-31 AM (v1.6.0 migration — Desktop wiki deprecation + Phase 1+2 re-run against ~/Repos/)`

2. **`## Next up` section** — close out items the prior session completed (move them into the "Done this session" of the prior session's worklist before copying, OR mark them `- [x]` if they slipped through), and surface today's actual first 2-3 next steps based on what's in flight.

3. **`## Done this session` section** — clear the contents of this section (the prior session's done items are now permanently captured in the committed `_decisions_log.md` and the prior session's WORKLIST history in git). Replace the body with a fresh header: `### <today's focus> (YYYY-MM-DD <AM|PM>)` and an empty bullet list ready to accumulate today's done items.

**Do not touch:**

- v1.6 candidates section and all sub-items (§1, §2, §3, §4a, §4b, §4c, §5, §6, §7, §8, §9, §9a, §9b, §10, §11, §11a, §11b, ... §11i)
- v1.7 candidates section (§12, §13, §14, §15)
- v1.8+ / strategic section (§16, §17, §18, §19)
- Maintenance / hygiene section
- Not on the list / explicitly deferred section
- The footer `_Owner: Pete Kastner..._` line

### Step 5: Verify byte-for-byte preservation of the untouched sections, then refresh the mirror

Use `diff` against the source file to confirm only the intended sections changed:

```bash
# Save the original fetched copy before editing (do this BEFORE Step 4)
cp /home/user/workspace/WORKLIST_<YYYY_MM_DD>.md /tmp/WORKLIST_<YYYY_MM_DD>_pre_edit.md

# After edits, compare
diff /tmp/WORKLIST_<YYYY_MM_DD>_pre_edit.md /home/user/workspace/WORKLIST_<YYYY_MM_DD>.md

# Refresh the undated mirror so the two files stay byte-identical
cp /home/user/workspace/WORKLIST_<YYYY_MM_DD>.md /home/user/workspace/WORKLIST.md

# Optional sanity check: shasums must match
shasum -a 256 /home/user/workspace/WORKLIST_<YYYY_MM_DD>.md /home/user/workspace/WORKLIST.md
```

Every diff hunk must be inside one of the three editable sections (Last updated header, Next up, Done this session). Any diff hunk outside those sections is a bug — revert it. After the diff check passes, refresh the mirror so `WORKLIST.md` matches the edited dated file.

### Step 6: Re-audit the open-item inventory

Re-run the audit from Step 3 against the edited file. Open-item count should equal:

```
(pre-edit open count) - (items legitimately closed in this edit)
```

If the count is off, do not proceed. Roll back and investigate.

### Step 7: Brief Pete

Surface to Pete:

- The new dated filename
- A 2-3 line summary of what changed in the editable sections
- The carry-forward count: "Preserved N open items across {count} sections — nothing lost"
- The proposed next concrete action for today

Wait for Pete's go-ahead before doing any further work.

## Invariants

Mandatory; never skip:

1. **Source of truth is `origin/main` of `aberdeen-group-archive`**, not any workspace file. Fetch via `gh api`, not via stale local copies.
2. **Filename pattern is `WORKLIST_<YYYY_MM_DD>.md`** — underscores between date components, matching the decisions-log convention. Not ISO compact form, not integer-versioned.
3. **Workspace mirror rule (A)**: `WORKLIST.md` (no date) and today's `WORKLIST_<YYYY_MM_DD>.md` are kept byte-identical in workspace at all times. All edits target the dated file; the undated mirror is re-copied after every edit. Never edit `WORKLIST.md` directly.
4. **Only three sections may be edited**: `**Last updated:**` header line, `## Next up`, `## Done this session`. Everything else is byte-frozen.
5. **Open-item count is the safety net** — pre-edit count minus legitimately closed items must equal post-edit count.
6. **No commit during the new-day setup**. The new dated file lives in workspace until the EOD batch commit (per `kastner-github` skill's daily session workflow).
7. **No deletion of the prior session's `WORKLIST_<date>.md`** — keep the full per-day chain in workspace for forensics.
8. **If the user has not yet asked you to start work today**, the new-day setup is the first concrete action; everything else (Phase 1+2 re-runs, masters edits, script delivery) waits until Pete acknowledges the carryover summary.

## Pre-flight checklist

Before any action:

1. Is today's date confirmed from session context (not assumed from memory)?
2. Has the previous session's EOD batch commit landed on `origin/main`?
3. Is there no pre-existing `WORKLIST_<today>.md` in workspace?
4. Have I fetched the canonical WORKLIST via `gh api` (not from a stale local file)?
5. Have I audited the section header + open-item counts before editing?
6. Have I edited only the three permitted sections?
7. Have I diff-verified that no other content drifted?
8. Have I re-audited the post-edit counts?
9. Have I briefed Pete with the preserved-count and the proposed next action?

## Cross-skill handoffs

- **For the EOD commit of the dated WORKLIST**: defer to `kastner-github` skill's daily session workflow (the dated file is included in the EOD batch commit, alongside `_decisions_log.md` append and any other touched files)
- **For decisions-log entries during today's session**: standalone artifact, separate filename convention (`decisions_log_entry_YYYY_MM_DD_<focus>_v1.md`), same EOD batch
- **For any masters CSV edits during today's session**: defer to `kastner-archive-pipeline` skill (Workflow A / B / C)

## Naming examples

| Date | Filename |
|---|---|
| 2026-05-31 | `WORKLIST_2026_05_31.md` |
| 2026-06-01 | `WORKLIST_2026_06_01.md` |
| 2026-12-25 | `WORKLIST_2026_12_25.md` |

Always four-digit year, two-digit month, two-digit day, underscores between.
