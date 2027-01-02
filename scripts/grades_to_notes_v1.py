#!/usr/local/bin/python3
"""grades_to_notes_v1.py (v1, 2027-01-01, by Claude) - Pete's saved grades: compare them with the scores, and save his comments as kw notes.

Reads the key from grade_claims_page_v1.py and the file Pete saved. Always prints the comparison.
--notes previews one note per study that has a comment from Pete; --notes --commit saves them in the wiki (no git commit).
Comments are kept word for word. Scores and ratings are never changed. Run --notes only after the studies have wiki pages.
It stops if the grades belong to another batch, if a study has no wiki page, or if a note already exists.
usage: grades_to_notes_v1.py --key KEY.json --grades GRADES.json [--notes [--commit]] [--wiki DIR]
"""
import argparse, collections as K, datetime as dt, json, statistics as st, subprocess, sys
from pathlib import Path
SAY = {'5': 'held up essentially as stated', '4': 'right direction; size or timing somewhat off', '3': 'mixed: part right, part wrong', '2': 'mostly wrong', '1': 'contradicted by events',
       'NE': 'not enough evidence on the page', 'NT': 'cannot be tested by later events'}


def line(name, q):
    if not q: print(f'{name:22} none graded'); return
    d = [b - a for a, b in q]
    print(f"{name:22} n {len(q):3} | Pete {st.mean(a for a, _ in q):.2f} | score {st.mean(b for _, b in q):.2f} | same {sum(x == 0 for x in d)} | within 1 {sum(abs(x) <= 1 for x in d)} | score higher {sum(x > 0 for x in d)}, lower {sum(x < 0 for x in d)}")


def main():
    p = argparse.ArgumentParser(); p.add_argument('--key', required=True); p.add_argument('--grades', required=True); p.add_argument('--notes', action='store_true'); p.add_argument('--commit', action='store_true')
    p.add_argument('--wiki', default=str(Path.home() / 'Repos/kastner-aberdeen-wiki')); a = p.parse_args(); key, G = json.load(open(a.key)), json.load(open(a.grades)); L = key['claims']
    if G.get('batch') != key['batch']: sys.exit(f"ERROR: the grades are for {G.get('batch')}, the key is for {key['batch']}; nothing done")
    for c in L: c['g'] = G.get(f"g{c['no']}"); c['t'] = ' '.join((G.get(f"n{c['no']}") or '').split())
    N = [c for c in L if (c['g'] or '').isdigit()]; pair = lambda X: [(float(c['g']), c['score']) for c in X]
    print(f"{key['batch']}: {len(N)} of {len(L)} given a number; other answers {dict(K.Counter(c['g'] or 'blank' for c in L if c not in N))}")
    line('random claims', pair([c for c in N if c['sample'] == 'random'])); line('models differed', pair([c for c in N if c['sample'] == 'models differ'])); line('all', pair(N))
    line("all but Pete's papers", pair([c for c in N if 'kastner' not in c['author'].lower()]))
    for c in N:
        if abs(float(c['g']) - c['score']) >= 2: print(f"  two or more apart: {c['obs_id']} Pete {c['g']}, score {c['score']:g}: {c['claim'][:110]} | {c['t']}")
    if not a.notes: return
    W, B = Path(a.wiki).expanduser(), K.OrderedDict(); day = dt.date.today().isoformat()
    for c in L:
        if c['g'] != 'NK' and (c['g'] or c['t']): B.setdefault(c['study_id'], []).append(c)
    B = {s: X for s, X in B.items() if any(c['t'] for c in X)}; slug = lambda s: f"note-pete-grades-{s}-{day}"
    bad = [f'no wiki page: {s}' for s in B if not (W / f'wiki/studies/study-{s}.md').exists()] + [f'note exists: {slug(s)}' for s in B if (W / f'wiki/notes/{slug(s)}.md').exists()]
    if bad: sys.exit('ERROR: nothing written\n  ' + '\n  '.join(bad))
    for s, X in B.items():
        o = [f"Pete's own grades and comments on claims from [study-{s}], given in a blind check of the {key['batch']} batch: Pete saw the claim and the evidence found, not any score. These are his views. They do not change the published scores.", '']; diff = False
        for c in X:
            o += [f"### {c['label'] or c['obs_id']}", '', f"- **Claim:** {c['claim']}", f"- **Observation:** `{c['obs_id']}`", '- **Pete\'s grade:** ' + ('none given' if not c['g'] else (f"{c['g']} of 5 ({SAY[c['g']]})" if c['g'].isdigit() else SAY[c['g']]))]
            d = float(c['g']) - c['score'] if (c['g'] or '').isdigit() else None; diff |= bool(d)
            o += [f"- **Score on {day}:** {c['score']:g} of 5" + ('' if d is None else ' (same)' if d == 0 else f" (Pete is {'higher' if d > 0 else 'lower'} by {abs(d):g})")] + (['', '> ' + c['t'].replace('[', '&#91;')] if c['t'] else []) + ['']
        r = subprocess.run([sys.executable, '-B', str(W / 'scripts/kw_note.py'), '--title', f"Pete's grades: {X[0]['title']}", '--slug', slug(s), '--body', '\n'.join(o), '--author', 'pete', '--tags', 'topic/prescience-' + ('dispute' if diff else 'review')] + (['--commit'] if a.commit else []), capture_output=True, text=True)
        if r.returncode: sys.exit(f'ERROR: kw note failed for {s}: {r.stderr[-500:]}')
        print(('saved ' if a.commit else 'would save ') + slug(s)) if a.commit else print(r.stdout)
    print('notes', len(B), '| comments', sum(bool(c['t']) for X in B.values() for c in X), '| saved' if a.commit else '| preview only')


if __name__ == '__main__': main()
