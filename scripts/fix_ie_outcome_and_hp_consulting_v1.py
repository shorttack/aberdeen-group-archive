#!/usr/local/bin/python3
"""fix_ie_outcome_and_hp_consulting_v1.py - corrections Pete approved on 2026-12-25.
1. Intelligent Electronics did not go bankrupt in 1996: it sold its businesses in July 1997 and Xerox bought the rest in May 1998.
   Inacom filed in June 2000, not 2001. Fixes the ERP, Compaq-Dell and SAP texts, the expert-report package and the masters.
2. HP Chapter 7: "Big Consulting" moves to Fiorina's era.
Writes NEW versions of the texts in Kastner_Only (never overwrites one). No rows, columns or scores added or removed.
Dry run by default; --commit backs up, then writes."""
import argparse,csv,datetime as dt,io,shutil,sys
from pathlib import Path
csv.field_size_limit(10**9); R=Path(__file__).resolve().parent.parent; V=R.parent/'Kastner_Only/Memoirs, Volume 2/final'
a=argparse.ArgumentParser(); a.add_argument('--commit',action='store_true'); a=a.parse_args()
S='https://www.sec.gov/Archives/edgar/data/'
SALE=S+'814430/000081443097000031/0000814430-97-000031.txt'; XRX=S+'108772/0000108772-98-000013.txt'
MA=S+'814249/0001104659-00-000165.txt'; IN=S+'818815/000089914000000278/0000899140-00-000278-0001.txt'
nSALE=f'Intelligent Electronics, Form 10-Q for the quarter ended November 1, 1997 — {SALE}'; nX=f'Xerox, Form 8-K, May 20, 1998 — {XRX}'
nM=f'MicroAge, Form 8-K, April 13, 2000 — {MA}'; nI=f'InaCom, Form 8-K, June 16, 2000 — {IN}'
T={}
T['2026-kastner-hp-after-minicomputer']=('HP_NARRATIVE_KASTNER_v4-final.md','HP_NARRATIVE_KASTNER_v5-final.md',[
 ("Knowing him did us no good. In 2005 Hurd and Ann Livermore, who ran HP's enterprise business, declined to work with Aberdeen. They surrounded themselves with Big Consulting instead. The trusted-advisor chair had new occupants.",
  "Knowing him did us no good. Under Fiorina, HP had surrounded itself with Big Consulting, and the trusted-advisor chair had new occupants. In 2005 Hurd and Ann Livermore, who ran HP's enterprise business, declined to work with Aberdeen. Hurd cut the big firms too: HP's spending on the likes of McKinsey and Bain went from about $100 million a year to almost nothing⁵⁴.")],
 '\n54. Bloomberg Businessweek, "Can Meg Whitman Reverse Hewlett-Packard\'s Free Fall?" (January 10, 2013), reprinted at https://billgeorge.org/blog/can-meg-whitman-reverse-hewlett-packards-free-fall/',"53. The Register,")
T['2026-kastner-erp-beyond-sap']=('ERP_NARRATIVE_KASTNER_v2-final.md','ERP_NARRATIVE_KASTNER_v3-final.md',[
 ("The failed implementation was one cause of IE's 1996 bankruptcy among several;","The failed implementation was one cause among several of IE's exit from PC distribution in 1997⁵⁰;"),
 ("IE filed for bankruptcy in 1996 and was liquidated by 1997. MicroAge followed in 2000 and Inacom in 2001⁶.","IE sold its distribution businesses in July 1997⁵⁰, and Xerox bought what was left in May 1998⁵¹. MicroAge filed for bankruptcy in April 2000⁵² and Inacom in June 2000⁵³.")],
 f'\n50. {nSALE}\n51. {nX}\n52. {nM}\n53. {nI}',"49. Torck,")
T['2026-kastner-compaq-dell-pc-clones-split']=('COMPAQ_DELL_NARRATIVE_KASTNER_v6-final.md','COMPAQ_DELL_NARRATIVE_KASTNER_v7-final.md',[
 ("I told the court IE was not viable, and the market proved it: Intelligent Electronics went bankrupt in 1996 and was liquidated by 1997; MicroAge followed into bankruptcy in 2000; Inacom in 2001. ²² Three mid-tier distributors erased inside five years.",
  "I told the court IE had not been viable, and the market had already settled it: Intelligent Electronics sold its distribution businesses in July 1997, ⁵⁸ and Xerox bought what was left in May 1998. ⁵⁹ MicroAge filed for bankruptcy in April 2000, ⁶⁰ and Inacom in June 2000. ⁶¹ Three mid-tier distributors erased inside three years."),
 ("I called both IE's death and the distribution shakeout. ²²","I called the distribution shakeout. ²²"),
 ("We called the collapse of PC distribution in my IE v Andersen testimony and watched IE, MicroAge, and Inacom fall exactly as predicted. ²²",
  "We called the shakeout in PC distribution in my June 1999 IE v Andersen report. ²² IE was already gone; MicroAge and Inacom fell within a year. ⁶⁰ ⁶¹")],
 f'\n58. {nSALE}\n59. {nX}\n60. {nM}\n61. {nI}',"57. `study-linuxcare")
T['2026-kastner-sap-r3-hana-longitudinal']=('sap-r3-hana-longitudinal-study-v4.md','sap-r3-hana-longitudinal-study-v5.md',[
 ("The prescience of that judgment is documented in the outcomes: IE went bankrupt in 1996;","The outcomes bear that judgment out: IE sold its distribution businesses in 1997 and Xerox bought what was left in 1998;"),
 ("(MicroAge 2000, Inacom 2001; Ingram and Tech Data/TD SYNNEX the survivors)","(MicroAge and Inacom both bankrupt in 2000; Ingram and Tech Data/TD SYNNEX the survivors)"),
 ("OBS-011 (1999, high; outcome) — IE bankruptcy 1996.",f"OBS-011 (outcome) — IE's 1997 sales and 1998 purchase by Xerox. {nSALE}; {nX}"),
 ("OBS-012, OBS-013, OBS-033, OBS-034 (1999, high; outcome) — PC-distribution consolidation to 2–3 players (MicroAge 2000, Inacom 2001; Ingram + Tech Data/TD SYNNEX survivors).",
  f"OBS-012, OBS-013, OBS-033, OBS-034 (outcome) — PC-distribution consolidation to 2–3 players (MicroAge and Inacom bankruptcies, 2000; Ingram + Tech Data/TD SYNNEX survivors). {nM}; {nI}")],None,None)
edits={}; new={}
def sub(b,pairs,f):
    for o,n in pairs:
        assert b.count(o)==1,(str(f),o[:80],b.count(o)); b=b.replace(o,n)
    return b
def ed(f,pairs):
    f=R/f; edits[f]=sub(edits[f] if f in edits else f.read_bytes().decode(),pairs,f)
def text(b,pairs,notes,anchor,f):
    b=sub(b,pairs,f)
    if notes:
        L=b.split('\n'); k=[i for i,l in enumerate(L) if l.startswith(anchor)]; assert len(k)==1,(f,anchor,k); L[k[0]]+=notes; b='\n'.join(L)
    return b
for sid,(old,nw,pairs,notes,anc) in T.items():
    assert not (V/nw).exists(),nw; new[V/nw]=text((V/old).read_bytes().decode(),pairs,notes,anc,old)
    d=f'kastner-author/{sid}/'
    for x in('source/original_text.md','source/_raw_text.txt'): f=R/d/x; edits[f]=text(f.read_bytes().decode(),pairs,notes,anc,f)
    for f in(R/'_master_studies.csv',R/d/'data/studies.csv'):   # source_file cell of this study only
        b=edits.get(f) or f.read_bytes().decode(); rs=list(csv.DictReader(io.StringIO(b,newline=''))); cur=next(r for r in rs if r['study_id']==sid)['source_file']
        L=b.splitlines(True); k=[i for i,l in enumerate(L) if l.startswith(f'"{sid}",')]; assert len(k)==1 and L[k[0]].count(f'"{cur}"')==1,(f,cur); L[k[0]]=L[k[0]].replace(f'"{cur}"',f'"{nw}"'); edits[f]=''.join(L)
ed('kastner-author/2026-kastner-compaq-dell-pc-clones-split/README.md',[('COMPAQ_DELL_NARRATIVE_KASTNER_v5-final.md','COMPAQ_DELL_NARRATIVE_KASTNER_v7-final.md')])
ed('kastner-author/2026-kastner-sap-r3-hana-longitudinal/README.md',[('sap-r3-hana-longitudinal-study-v3.md','sap-r3-hana-longitudinal-study-v5.md')])
# records
I='kastner-ie-v-andersen-expert-report-3de98a'; P=f'kastner-author/{I}/'; U=' [unproven 2026-12-24: later outcome, no source cited; confidence was \'verified\']'
def row(f,start,pairs):
    f=R/f; b=edits.get(f) or f.read_bytes().decode(); L=b.splitlines(True); k=[i for i,l in enumerate(L) if l.startswith(start)]; assert len(k)==1,(f,start,k); L[k[0]]=sub(L[k[0]],pairs,(f,start)); edits[f]=''.join(L)
O={11:[('"1996","bankruptcy-filing","IE filed for bankruptcy in 1996 and was liquidated by 1997"','"1998","company-sale","IE sold its distribution businesses to Ingram Micro and GE Capital in July 1997; Xerox completed its purchase of the remaining company on May 20, 1998"'),
       ('Confirmed outcome; IE ceased operations entirely',f'Corrected 2026-12-25: earlier text said bankrupt in 1996. Sources: {SALE} ; {XRX}')],
   12:[('MicroAge filed for bankruptcy in 2000','MicroAge filed for bankruptcy on April 13, 2000'),("Validates Kastner's consolidation thesis",f"Supports Kastner's consolidation thesis. Source: {MA}")],
   13:[('"2001","bankruptcy-filing","Inacom filed for bankruptcy in 2001','"2000","bankruptcy-filing","Inacom filed for bankruptcy on June 16, 2000'),('Further validates industry consolidation prediction',f'Supports the industry consolidation prediction. Corrected 2026-12-25: earlier text said 2001. Source: {IN}')]}
for n,p in O.items():
    row('_master_observations.csv',f'"{I}-OBS-0{n}"',p+[(U,''),('"unproven"','"verified"')]); row(P+'data/observations.csv',f'"{I}.0{n}"',p)
E11=[('"1996","ie-many-causes","The failed implementation was one of several causes of Intelligent Electronics\' 1996 bankruptcy,','"1997","ie-many-causes","The failed implementation was one of several causes of Intelligent Electronics\' 1997 exit from PC distribution,')]
for f in('_master_observations.csv','kastner-author/2026-kastner-erp-beyond-sap/data/observations.csv'): row(f,'"2026-kastner-erp-beyond-sap-OBS-011"',E11)
for f in(P+'data/entities.csv','other-authors/_known_entities.csv'):
    row(f,'"intelligent-electronics"',[('"1982-1997"','"1982-1998"'),('filed bankruptcy 1996; liquidated 1997','sold its distribution businesses 1997; acquired by Xerox 1998')]); row(f,'"inacom"',[('"1982-2001"','"1982-2000"'),('filed bankruptcy 2001','filed bankruptcy 2000')])
for f in('README.md','schema/schema_org.json','datapackage.json'): ed(P+f,[('that went bankrupt in 1996-97','that sold its distribution businesses in 1997 and was bought by Xerox in 1998')])
# checks: same rows and columns, valid CSV
for f,b in edits.items():
    old=f.read_bytes().decode()
    if f.suffix=='.csv':
        x,y=(list(csv.reader(io.StringIO(t,newline=''))) for t in(old,b)); assert [len(r) for r in x]==[len(r) for r in y]; print(f"{str(f.relative_to(R)):90} rows {len(x)-1} -> {len(y)-1}, rows changed {sum(p!=q for p,q in zip(x,y))}")
    else: print(f"{str(f.relative_to(R)):90} lines changed {len(set(b.splitlines())-set(old.splitlines()))}")
for f in new: print('NEW',f)
if not a.commit: sys.exit('DRY RUN - nothing written')
bk=R.parent/f"Perplexity_Only/backups/fix_ie_outcome_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
for f in edits: g=bk/f.relative_to(R); g.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(f,g)
for f,b in {**edits,**new}.items(): f.write_bytes(b.encode())
print('backup',bk,'\nCOMMITTED')
