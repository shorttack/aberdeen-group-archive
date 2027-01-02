#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): the comparison file is in Claude-Only/held_text. Replaces check_held_text_v1.py, which is kept unchanged.
"""check_held_text_v2.py - is a new document's text already inside a study the archive holds, including the bulk "Abstracts" studies?

Comparing SHA-1s misses a page that was cut out of a longer one: on 2027-01-01, 99 abstracts cut from 11 held "Abstracts" pages looked new.
This compares the words themselves (runs of six) and the source address, for every file in the batch, before anything is paid for.

  check  --work WORK [--root REPO] [--held FILE]    reads WORK/files.json (sha1, title, original_url) and WORK/text/{sha1}.txt; writes WORK/held_check.csv
  update --work WORK --held FILE [--commit]         after the live write: adds the new studies' text, so the next batch is compared with them too

Verdicts:  held = at least half of the text is in a held study.   new = under 5%, address unknown, no similar title.   review = anything else.
ingest_harvest_v7.py will not add a "held" or "review" document as a new study until the "approved" column says why. A rerun keeps what "approved" says.
"""
import argparse, collections as C, csv, difflib, json, re, shutil, sys, time
from pathlib import Path
csv.field_size_limit(10**9); HELD = Path.home() / 'Archive/Claude-Only/held_text/held_text.json'
rd = lambda p: list(csv.DictReader(open(p, newline='', encoding='utf-8-sig')))
W = lambda t: re.findall(r'[a-z0-9]+', t.lower().replace('\u2019', '').replace("'", ''))
runs = lambda w, k=6: {hash(' '.join(w[i:i + k])) for i in range(len(w) - k + 1)}
address = lambda u: re.sub(r'^(https?://)?(www\d?\.)?', '', re.sub(r'^https?://web\.archive\.org/web/\d+[a-z_]*/', '', u.strip().lower())).replace(':80/', '/').split('#')[0].rstrip('/')
plain = lambda s: re.sub(r'\W+', ' ', s.lower()).strip()
def check(a):
    R = Path(a.root); work = Path(a.work); S = {r['study_id']: r for r in rd(R / '_master_studies.csv')}; T = {i: t for i, t in json.load(open(a.held)).items() if i in S and len(t) > 40}
    Q = C.defaultdict(list); [Q[o['study_id']].append(o['metric_value']) for o in rd(R / '_master_observations.csv') if o['study_id'] in S and o['study_id'] not in T]
    QR = {i: z for i, v in Q.items() if len(z := set().union(*(runs(W(q)) for q in v))) >= 30}
    print('held studies', len(S), '| compared by full text', len(T), '| by their quotations', len(QR), '| by title and address only', len(S) - len(T) - len(QR))
    at = C.defaultdict(set); [at[address(r['original_url'])].add(r['study_id']) for r in rd(R / 'data_sources/internet_archive_links.csv') if r['original_url']]; [at[address(r['source_file'])].add(i) for i, r in S.items() if r['source_file'].startswith('http')]
    inv = C.defaultdict(list); [inv[h].append(i) for i, t in T.items() for h in runs(t)]; TT = [(plain(r['title']), i) for i, r in S.items()]
    f = work / 'held_check.csv'; old = {r['sha1']: r['approved'] for r in rd(f)} if f.exists() else {}; out = []; seen = set()
    for p in json.load(open(work / 'files.json')):
        if p['sha1'] in seen: continue
        seen.add(p['sha1']); w = W((work / 'text' / f"{p['sha1']}.txt").read_text()); x = runs(w); y = {h for h in x if len(inv.get(h, ())) <= 12} or x  # runs in more than 12 studies are boilerplate
        c = C.Counter(i for h in y for i in inv.get(h, ())); i, k = c.most_common(1)[0] if c else ('', 0); share = k / max(1, len(y)); ad = sorted(at.get(address(p.get('page_url') or p['original_url']), ())); why = []
        t = plain(p.get('title') or ''); similar = [z for s, z in TT if len(t) > 12 and ((t in s or s in t) and min(len(t), len(s)) > 18 or (m := difflib.SequenceMatcher(None, t, s)).real_quick_ratio() > .85 and m.quick_ratio() > .85 and m.ratio() > .85)]
        quoted = [z for z, v in QR.items() if len(v & x) / len(v) >= .5]
        if len(w) < 40: why.append('too little text to compare')
        if .05 <= share < .5: why.append('part of the text is in a held study')
        if ad and share < .5: why.append('address already listed under ' + ' ; '.join(ad))
        if similar and share < .5: why.append('similar title: ' + ' ; '.join(similar[:3]))
        if quoted: why.append('holds the quotations of ' + ' ; '.join(quoted[:3]))
        v = 'held' if share >= .5 and len(w) >= 40 else 'review' if why else 'new'
        out.append(dict(sha1=p['sha1'], verdict=v, held_study=i if share >= .05 else '', held_title=S[i]['title'] if share >= .05 else '', share=f'{share:.2f}', address_study=' ; '.join(ad), words=len(w), why=' | '.join(why), title=p.get('title') or '', original_url=p.get('page_url') or p['original_url'], approved=old.get(p['sha1'], '')))
    with open(f, 'w', newline='', encoding='utf-8') as h: z = csv.DictWriter(h, out[0].keys(), quoting=csv.QUOTE_ALL); z.writeheader(); z.writerows(out)
    n = C.Counter(r['verdict'] for r in out); print(len(out), 'documents:', ', '.join(f'{n[k]} {k}' for k in ('new', 'held', 'review'))); print('held, by study:', *[f'\n  {k:4d}  {i}' for i, k in C.Counter(r['held_study'] for r in out if r['verdict'] == 'held').most_common()])
    [print('REVIEW' if r['verdict'] == 'review' else 'NEW   ', r['sha1'][:8], r['share'], r['title'][:60] or r['original_url'][-60:], '|', r['why'][:150]) for r in out if r['verdict'] != 'held']; print('written', f)
def update(a):
    work = Path(a.work); sha = {d['id']: d['sha1'] for d in json.load(open(work / 'decided.json'))}; T = json.load(open(a.held)); n = len(T); add = {}
    for r in rd(work / 'ingest_map.csv'): add[r['study_id']] = W((work / 'text' / f"{sha[r['harvest_item']]}.txt").read_text())
    print('studies with text', n, '| from this batch', {k: len(v) for k, v in add.items()}, '| not there before', len(set(add) - set(T)))
    if not a.commit: print('DRY RUN: nothing written'); return
    h = Path(a.held); shutil.copy2(h, h.with_name(f"{h.stem}_before_{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}.json")); T.update(add); t = h.with_suffix('.tmp'); t.write_text(json.dumps(T)); t.replace(h); print('WROTE', h, len(T))
p = argparse.ArgumentParser(); p.add_argument('what', choices=['check', 'update']); p.add_argument('--work', required=True); p.add_argument('--root', default=str(Path.home() / 'Archive/aberdeen-group-archive')); p.add_argument('--held', default=str(HELD)); p.add_argument('--commit', action='store_true')
if __name__ == '__main__': a = p.parse_args(); (check if a.what == 'check' else update)(a)
