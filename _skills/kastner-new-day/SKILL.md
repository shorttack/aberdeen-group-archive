---
name: kastner-new-day
description: "On-call only. Open a new working day on Pete Kastner's Aberdeen archive: confirm the last close-out, read the CSV worklist and propose the first step. Load ONLY when the user explicitly says 'run kastner-new-day', 'kastner new day skill' or 'start a new-day worklist', never on generic phrases like 'new day' or 'good morning'."
metadata:
  author: pete-kastner
  version: '2.0'
---

# Kastner New Day

The worklist lives in two masters at the archive root: `_master_worklist.csv` (items) and `_master_sessions.csv` (one row per session).
`in-process/WORKLIST.md` is a rendered view. Never edit it by hand and never keep dated `WORKLIST_<date>.md` copies.

## Steps

1. Work in `~/Archive/aberdeen-group-archive` on the Mac.
2. Confirm the last close-out: `git status --short | head`, `git log -1 --format='%h %ad %s'`, and `git fetch && git status -sb`. If yesterday's work is uncommitted, say so. Do not commit it; the user closes the day with "end of day".
3. Read the open items:

   ```bash
   cd ~/Archive/aberdeen-group-archive
   /usr/local/bin/python3 scripts/wl_v1.py show
   ```

4. Count the open items before and after any change to the list. The difference must equal the items added minus those closed, deferred or dropped.
5. Record changes only with `wl_v1.py` (`add`, `edit`, `close --note`, `defer`, `drop`, `session`), then run `/usr/local/bin/python3 scripts/render_worklist_v1.py --write`.
6. Tell the user, in a few lines: the last commit, the number of open items, anything uncommitted or waiting on them, and one proposed first step. Wait for their go-ahead.

Done when the brief is sent and no file has been committed.

For master edits use `kastner-archive-pipeline`. For the close-out use `kastner-eod`.
