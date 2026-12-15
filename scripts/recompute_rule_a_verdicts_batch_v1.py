#!/usr/bin/env python3
"""recompute_rule_a_verdicts_batch_v1.py -- written by the agent (Perplexity), 2026-12-15.

Recompute Rule A study verdicts after a Pass C promote, for a list of study_ids.
Only studies whose existing prescience_rationale starts with "Rule A over" are
rewritten (math-driven, Path A). Studies with an authored rationale (Path B or
hand-written) are NEVER changed; the script prints their Rule A mean for review.

Rule A: used = scores not '' and not -1; none -> not-applicable;
        mean>=3.5 high; mean>=2.0 medium; else low.
Dry-run default; --commit writes. One backup, QUOTE_ALL, row parity checked.
Usage: python3 recompute_rule_a_verdicts_batch_v1.py --ids-file FILE [--commit]
"""
import csv, shutil, sys, argparse, datetime, statistics
from pathlib import Path
A = Path.home()/'Desktop/Archive/aberdeen-group-archive'
STUD = A/'_master_studies.csv'; SCORES = A/'_master_prescience_scores.csv'
ap = argparse.ArgumentParser(); ap.add_argument('--ids-file', required=True); ap.add_argument('--commit', action='store_true')
a = ap.parse_args()
ids = [s for s in Path(a.ids_file).read_text().strip().split(',') if s]
used = {s: [] for s in ids}
for r in csv.DictReader(open(SCORES, newline='')):
    s = r['study_id']
    if s in used:
        v = (r.get('prescience_score') or '').strip()
        if v in ('', '-1'): continue
        try: used[s].append(float(v))
        except ValueError: pass
with open(STUD, newline='') as f:
    rd = csv.reader(f); H = next(rd); rows = list(rd)
n0 = len(rows); ix = {c: i for i, c in enumerate(H)}
byid = {r[ix['study_id']]: r for r in rows}
changed = kept = 0
for s in ids:
    r = byid.get(s)
    if r is None: print(f'MISSING  {s}'); continue
    u = used[s]
    if not u: verdict, m = 'not-applicable', None
    else:
        m = statistics.mean(u)
        verdict = 'high' if m >= 3.5 else 'medium' if m >= 2.0 else 'low'
    ms = f'{m:.2f}' if m is not None else 'n/a'
    old_v, old_r = r[ix['prescience']], r[ix['prescience_rationale']]
    if not old_r.startswith('Rule A over'):
        kept += 1
        print(f'KEPT (authored rationale)  {s}: verdict stays {old_v!r}; Rule A now would be {verdict} (mean {ms}, n={len(u)})')
        continue
    new_r = f'Rule A over {len(u)} scored obs (Pass C v7): mean={ms} -> {verdict} [high>=3.5, medium>=2.0].'
    flag = 'CHANGED' if verdict != old_v else 'same'
    print(f'{flag:8} {s}: {old_v} -> {verdict}  (mean {ms}, n={len(u)})')
    r[ix['prescience']] = verdict; r[ix['prescience_rationale']] = new_r
    changed += verdict != old_v
assert len(rows) == n0
print(f'[studies] rows={len(rows)} (parity preserved); verdict changes={changed}; authored kept={kept}')
if a.commit:
    ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    b = STUD.with_suffix(STUD.suffix + f'.bak_rule_a_batch_{ts}'); shutil.copy2(STUD, b); print('backup:', b)
    with open(STUD, 'w', newline='') as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL); w.writerow(H); w.writerows(rows)
    print('WROTE', STUD)
else:
    print('DRY-RUN only. Pass --commit to write.')
