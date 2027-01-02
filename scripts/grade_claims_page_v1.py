#!/usr/local/bin/python3
"""grade_claims_page_v1.py (v1, 2027-01-01, by Claude) - a blind grading page for Pete from a scored ingest batch.

Run it after out_v4.py and before the scores are written to the masters. It reads the batch's scoring folder:
claims_used.json, evidence_checked.json, judged.jsonl (and sol/, look2/), apply_input_b/evidence_master_input_claims_v2.csv.
It writes two files to --out: grading_page_<batch>.html for Pete, and grading_key_<batch>.json, which holds the scores. Never send Pete the key.

Half the claims are drawn at random from all scored claims; only these measure how well the scoring agrees with Pete.
The rest are claims the models disagreed on. The key says which is which. No model call, no change to the archive.
usage: grade_claims_page_v1.py --scoring DIR --batch NAME --out DIR [--count 30] [--per-study 4] [--seed 7]
"""
import argparse, collections as K, csv, html, json, random, re, sys
from pathlib import Path
ANS = [('5', 'Held up essentially as stated'), ('4', 'Right direction; size or timing somewhat off'), ('3', 'Mixed: part right, part wrong'), ('2', 'Mostly wrong'),
       ('1', 'Contradicted by events'), ('NE', 'Not enough evidence here'), ('NT', 'Cannot be tested by later events'), ('NK', 'I do not know this subject')]
h = lambda s: html.escape(str(s or ''), quote=True)
num = lambda x: float(x) if str(x) in ('1', '2', '3', '4', '5') else None
CSS = '''body{font:18px/1.5 Georgia,serif;max-width:46rem;margin:0 auto;padding:1.5rem 1rem 9rem;color:#1c1c1c;background:#fdfcf9}h1{font-size:1.8rem;margin:.2em 0}h2{font-size:1.15rem;margin:0}h3{font-size:1rem;margin:1rem 0 .2rem}section{border-top:2px solid #bbb;padding:1.6rem 0}.m,.w{color:#555;margin:.2rem 0}.cl{font-size:1.25rem;margin:.7rem 0}li{margin:.5rem 0;overflow-wrap:anywhere}fieldset{border:1px solid #999;border-radius:6px;margin:1rem 0;padding:.5rem 1rem}fieldset label{display:block;padding:.4rem 0;cursor:pointer}textarea{display:block;width:100%;box-sizing:border-box;font:inherit;padding:.4rem}#bar{position:fixed;bottom:0;left:0;right:0;background:#1f3a4d;color:#fff;padding:.7rem 1rem;display:flex;flex-wrap:wrap;gap:.6rem;align-items:center}button{font:inherit;padding:.35rem .8rem}'''
JS = '''const N=%d,B=%s,K="aberdeen_grades_"+B;let d={};try{d=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){}d.batch=B;
const I=document.querySelectorAll("section input,section textarea"),P=document.getElementById("p");
I.forEach(x=>{if(x.type=="radio")x.checked=d[x.name]==x.value;else if(d[x.name])x.value=d[x.name];x.addEventListener("input",()=>{d[x.name]=x.value;try{localStorage.setItem(K,JSON.stringify(d))}catch(e){}show()})});
function show(){let n=0;for(let i=1;i<=N;i++)if(d["g"+i])n++;P.textContent=n+" of "+N+" graded"}show();
const out=()=>JSON.stringify(d,null,1);
document.getElementById("next").onclick=()=>{for(let i=1;i<=N;i++)if(!d["g"+i]){document.getElementById("c"+i).scrollIntoView();return}};
document.getElementById("save").onclick=()=>{const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([out()],{type:"application/json"}));a.download=K+".json";a.click()};
document.getElementById("copy").onclick=async()=>{try{await navigator.clipboard.writeText(out());P.textContent="Copied. Paste it to Claude."}catch(e){const t=document.getElementById("txt");t.hidden=false;t.value=out();t.scrollIntoView();t.select();P.textContent="Copy the text in the box."}};'''


def main():
    p = argparse.ArgumentParser(); p.add_argument('--scoring', required=True); p.add_argument('--batch', required=True); p.add_argument('--out', required=True)
    p.add_argument('--count', type=int, default=30); p.add_argument('--per-study', type=int, default=4); p.add_argument('--seed', type=int, default=7); a = p.parse_args()
    if not re.fullmatch(r'[a-z0-9_]+', a.batch): sys.exit('ERROR: --batch takes lowercase letters, digits and underscores')
    D, O = Path(a.scoring).expanduser(), Path(a.out).expanduser(); csv.field_size_limit(10**9)
    page, key = O / f'grading_page_{a.batch}.html', O / f'grading_key_{a.batch}.json'
    if page.exists() or key.exists(): sys.exit(f'ERROR: {a.batch} already has a page or key in {O}; nothing written')
    f = D / 'apply_input_b/evidence_master_input_claims_v2.csv'
    if not f.exists(): sys.exit(f'ERROR: {f} is missing; run out_v4.py first')
    score = {r['obs_id']: r for r in csv.DictReader(open(f, newline='', encoding='utf-8'))}
    said, used = K.defaultdict(dict), K.defaultdict(set)
    for j in (D / 'judged.jsonl', D / 'sol/judged.jsonl', D / 'look2/judged.jsonl'):
        for r in map(json.loads, open(j)) if j.exists() else ():
            if num(r['score']) is not None: said[r['n']][r['model']] = num(r['score'])
            used[r['n']].update(r.get('used') or [])
    ev = K.defaultdict(dict)
    for j in (D / 'evidence_checked.json', D / 'look2/evidence_new.json'):
        for e in json.load(open(j)) if j.exists() else ():
            if e.get('status', 'found') == 'found' and e['url'].startswith('http'):
                for n in e.get('statements') or []: ev[n].setdefault(re.sub(r'\W+', '', e['quote'].lower()), e)
    C = [c for c in json.load(open(D / 'claims_used.json')) if c['obs_id'] in score and float(score[c['obs_id']]['prescience_score']) > 0 and ev.get(c['n'])]
    if not C: sys.exit('ERROR: no scored claim with a quotation; nothing written')
    R = random.Random(a.seed); R.shuffle(C); pick, per, got = [], K.Counter(), set()
    def take(pool, upto, why):
        for cap in range(1, a.per_study + 1):          # every study gets one before any study gets two
            for c in pool:
                if len(pick) < upto and c['n'] not in got and per[c['study']] < cap: pick.append((c, why)); got.add(c['n']); per[c['study']] += 1
    spread = lambda c: max(said[c['n']].values(), default=0) - min(said[c['n']].values(), default=0)
    take(C, (a.count + 1) // 2, 'random'); take(sorted((c for c in C if spread(c) >= 1), key=spread, reverse=True), a.count, 'models differ'); take(C, a.count, 'extra')
    R.shuffle(pick); S, keys = [], []
    for i, (c, why) in enumerate(pick, 1):
        q = sorted(ev[c['n']].values(), key=lambda e: e['url'] not in used[c['n']])[:8]; R.shuffle(q); r = score[c['obs_id']]
        t = re.sub(r'\s*\[Grade only this point:.*$', '', c.get('text') or '', flags=re.S)
        keys.append(dict(no=i, obs_id=c['obs_id'], study_id=c['study'], title=c['title'], author=c.get('author') or '', label=c.get('label') or '', claim=c['claim'], score=float(r['prescience_score']), scorer=r['model'], models=said[c['n']], sample=why))
        S.append(f"<section id=c{i}><h2>{i}. {h(c['title'])}</h2><p class=m>{h(c.get('author'))}, {h(c['date'][:7])} · {h(c['kind'])}</p><p class=cl>{h(c['claim'])}</p>" + (f"<p class=w>In the paper: “{h(t)}”</p>" if t else '') + "<h3>What the searches found</h3><ul>"
                 + ''.join(f"<li>“{h(re.sub(r'\s+', ' ', e['quote']))}” <a href=\"{h(e['url'])}\" target=_blank rel=noreferrer>{h(e['url'].split('/')[2])}</a></li>" for e in q) + f"</ul><fieldset><legend>Your score for claim {i}</legend>"
                 + ''.join(f"<label><input type=radio name=g{i} value={v}> <b>{v if v.isdigit() else '–'}</b> {w}</label>" for v, w in ANS) + f"</fieldset><label>Your comment (optional)<textarea name=n{i} rows=2></textarea></label></section>")
    O.mkdir(parents=True, exist_ok=True); key.write_text(json.dumps(dict(batch=a.batch, scoring=str(D), claims=keys), indent=1, ensure_ascii=False))
    page.write_text(f'''<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Claims to grade: {h(a.batch)}</title><style>{CSS}</style><h1>{len(pick)} claims to grade</h1><p><b>Did what the analyst said hold up?</b> Judge each claim from the quotations under it. If you know from your own experience that they mislead, score what you believe is right and say so in the comment. No model's score is shown. Judge a claim with a condition (“if”, “unless”) with its condition, and advice by whether events showed it was sound.</p><p><b>Your comments are saved word for word as notes in the public wiki, under your name.</b> A claim you leave blank is skipped.</p><p>Your answers stay in this browser as you go. When you finish, press <b>Save my grades</b>, or press <b>Copy</b> and paste the result to Claude, which is easier on an iPad.</p>{''.join(S)}<textarea id=txt rows=8 hidden></textarea><div id=bar><span id=p></span><button id=next>Next ungraded</button><button id=save>Save my grades</button><button id=copy>Copy</button></div><script>{JS % (len(pick), json.dumps(a.batch))}</script></html>''')
    print(f"claims {len(pick)} from {len(per)} of {len({c['study'] for c in C})} studies |", dict(K.Counter(w for _, w in pick)), '|', page)


if __name__ == '__main__': main()
