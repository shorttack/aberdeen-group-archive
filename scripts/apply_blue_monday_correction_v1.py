#!/usr/local/bin/python3
"""Approved by Pete Kastner 2026-12-26. Dry run by default; --commit writes.
1. Blue Monday (August 1, 1988): Kastner spoke as a Digital marketing executive, a month before joining Aberdeen. He said
   Digital would more than triple its SIZE in transaction processing, not its share. The cost comparisons were Rick Case's.
2. Volume 1 timeline: Aberdeen founded 1988 (was 1990); independent work from 2007 (was 2006).
Prescience scores are not touched; the two affected scores are listed on the worklist for the rescoring."""
import csv,io,sys,shutil
from datetime import datetime,timezone
from pathlib import Path
csv.field_size_limit(10**9)
R=Path(__file__).resolve().parent.parent; C='--commit' in sys.argv
B=R.parent/'Perplexity_Only/backups'/('apply_blue_monday_correction_v1_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
F=R.parent/'Kastner_Only/Memoirs, Volume 2/final'
def save(p,data):
    if not C: return
    b=B/(p.relative_to(R) if R in p.parents else Path('final')/p.name)
    b.parent.mkdir(parents=True,exist_ok=True)
    if p.exists(): shutil.copy2(p,b)
    p.write_bytes(data)
def edit(p,pairs,out=None):
    t=p.read_bytes().decode('utf-8')
    for o,n in pairs:
        assert t.count(o)==1,(p,t.count(o),o[:80]); t=t.replace(o,n)
    if out: assert not out.exists(),out
    save(out or p,t.encode('utf-8')); print(f'{(out or p).name}: {len(pairs)} passages')
DB=[("I was one of the outside voices brought in to make the numbers case, and I made it hard. The record has me putting the transaction-processing market at twenty-one billion dollars a year and growing at twice the rate of the overall computer market; arguing that Digital's debit-credit cost per transaction was under a third of an IBM mainframe's and roughly half Tandem's; and pointing to the VAX 8830's debit-credit throughput approaching an IBM 3090 Model 200E at a fraction of the cost ⁶. I predicted Digital's TP share would triple, from under five percent to around fifteen, on the strength of the VAX and its ACMS transaction monitor ⁶.",
"I helped make the numbers case, and I was no outsider: on August 1, 1988, I was a Digital marketing executive, a month away from joining Aberdeen. The record has me putting the transaction-processing market at twenty-one billion dollars a year, growing at more than twice the rate of the overall computer market, with Digital holding less than five percent of it. Rick Case of Digital argued that its debit-credit cost per transaction was under a third of IBM's and half of Tandem's, and that the VAX 8830 nearly matched an IBM 3090 Model 200E that cost almost five times as much ⁶. I told the sales force that \"everyone projects\" Digital would \"more than triple its size in transaction processing in the next several years,\" and I quoted John Logan of Aberdeen: Digital \"may well become the vendor of choice for TP in the 1990s\" ⁶."),
("I will be honest about that prediction, because the archive is honest about it: it scored *low* on later review","I will be honest about those predictions, because the archive is honest about them: the event scored *low* on later review"),
("Digital did not triple its TP share and hold it; the VAX TP franchise","Digital did not become the vendor of choice; the VAX TP franchise"),
("Everything I said at Blue Monday was anchored","Everything we said at Blue Monday was anchored"),
("defensible on the day I said it.","defensible on the day we said it.")]
IN=[("A month later, I spoke at DEC's \"Blue Monday\" sales training. I put the TP market at $21 billion a year, growing at twice the rate of the computer market. I said DEC had less than 5% of it and that the share would triple.⁶ Aberdeen's John Logan went further: \"Digital may well become the vendor of choice for transaction processing in the 1990s.\"⁶",
"On August 1, a month before I joined Aberdeen, I spoke on DEC's \"Blue Monday\" sales training broadcast. I put the TP market at $21 billion a year, growing at more than twice the rate of the computer market. I said DEC had less than 5% of it, and that \"everyone projects\" DEC would \"more than triple its size in transaction processing in the next several years.\"⁶ Then I quoted Aberdeen's John Logan, who went further: \"Digital may well become the vendor of choice for TP in the 1990s.\"⁶"),
("Make no mistake, that was wrong. DEC never got there; Compaq bought it in 1998. The scorer gives the share call a 1, and it deserves it. I was too close to the vendor, and I was reading",
"Make no mistake, Logan's call was wrong, and I repeated it. DEC never got there; Compaq bought it in 1998. The scorer gives that call a 1, and it deserves it. My own forecast was about sales, and I have found no figures in the archive that settle it. I was too close to the vendor, because I was on its payroll, and I was reading"),
("DEC's TP share tripling (mine, 1988).","DEC as the vendor of choice for transaction processing (Logan's, which I repeated, 1988)."),
("The misses cluster where a sponsor was in the room: DEC in 1988, Crossroads in 1997, CA in 1999.","The misses cluster where an employer or a sponsor was in the room: DEC in 1988, when I worked there, Crossroads in 1997, CA in 1999.")]
A='kastner-author/2026-kastner-'
for n in ('original_text.md','_raw_text.txt'):
    edit(R/(A+'database-decade-rdbms/source/'+n),DB); edit(R/(A+'integration-wars/source/'+n),IN)
edit(F/'RDBMS_NARRATIVE_KASTNER_v4.md',DB,F/'RDBMS_NARRATIVE_KASTNER_v5.md'); edit(F/'INTEGRATION_NARRATIVE_KASTNER_v2-final.md',IN)
T='kastner-memoir/volume-1-appendix-career-timeline/'
TL=[('| 2006–present | Independent consultant','| 2007–present | Independent consultant'),('| 1990 | Startup | — | 4 partners | Founding |','| 1988 | Startup | — | 4 partners | Founding |')]
H=('complete financial history (1990–2006)','complete financial history (1988–2006)')
edit(R/(T+'source/original_text.md'),TL+[H]); edit(R/(T+'source/_raw_text.txt'),TL); edit(R/'kastner-memoir/Peter S Kastner Memoir, vol 1.md',TL); edit(R/(T+'README.md'),[H])
BM='dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc'; K=' Corrected 2026-12-26 against the transcript.'
V={
BM+'-OBS-003':dict(metric_value='Kastner: TP market $21 billion/year, growing at more than twice the rate of the overall computer market',notes='Kastner spoke as a Digital marketing executive, a month before he joined Aberdeen.'+K),
BM+'-OBS-004':dict(metric_value="Kastner: DEC has less than 5% of the TP market; 'everyone projects' it will more than triple its size in TP in the next several years",notes='Kastner spoke as a Digital marketing executive. The forecast is of size, not share.'+K),
BM+'-OBS-005':dict(metric_name='DEC TP business more than triples',metric_value="Kastner, as a Digital marketing executive: 'everyone projects' Digital will more than triple its size in transaction processing in the next several years",confidence='high',notes='Paired with actual-outcome OBS-006. Was recorded as a tripling of market share, which he did not say.'+K+' The existing prescience score graded the share wording and is to be redone.'),
BM+'-OBS-007':dict(metric_value="Logan (Aberdeen), as quoted by Kastner: 'Digital may well become the vendor of choice for TP in the 1990s'",source_page='00:05:58',notes="Aberdeen's headline finding, quoted by Kastner on the broadcast."+K),
BM+'-OBS-006':dict(metric_name='DEC TP business more than triples'),
'2026-kastner-integration-wars-OBS-004':dict(metric_name='Miss: Digital as transaction processing leader',metric_value="As a Digital marketing executive in August 1988, Kastner repeated John Logan's call that Digital may well become the vendor of choice for transaction processing in the 1990s. It did not."),
'2026-kastner-integration-wars-OBS-014':dict(metric_value="Aberdeen's architecture calls held up. The wrong calls cluster where an employer, sponsor or client was in the room: Digital in 1988, when Kastner worked there, Crossroads in 1997 and CA in 1999."),
'volume-1-appendix-career-timeline-OBS-033':dict(year_observed='1988',metric_value='4 partners at founding in 1988.'),
'volume-1-appendix-career-timeline-OBS-052':dict(year_observed='2007'),
'volume-1-appendix-career-timeline-OBS-082':dict(year_observed='1988'),
'volume-1-ch10-the-long-view-1966-2026-OBS-103':dict(year_observed='1988')}
def table(rel,fn,expect):
    p=R/rel; raw=p.read_bytes(); eol='\r\n' if b'\r\n' in raw[:3000] else '\n'
    r=csv.DictReader(io.StringIO(raw.decode('utf-8'),newline='')); rows=list(r); ch=0
    for x in rows:
        o=dict(x); fn(x)
        if x!=o:
            ch+=1
            for k in r.fieldnames:
                if x[k]!=o[k]: print(f'  {k}: {o[k][:230]!r}\n    -> {x[k][:230]!r}')
    print(f'{rel}: rows {len(rows)} -> {len(rows)}, changed {ch}'); assert ch==expect,(rel,ch,expect)
    s=io.StringIO(newline=''); w=csv.DictWriter(s,r.fieldnames,quoting=csv.QUOTE_ALL,lineterminator=eol); w.writeheader(); w.writerows(rows)
    save(p,s.getvalue().encode('utf-8'))
def obs(x): x.update(V.get(x['obs_id'],{}))
S=[("Aberdeen Group's John Logan and Peter Kastner predict DEC will become the TP vendor of choice in the 1990s;","Peter Kastner, then a Digital marketing executive, says Digital will more than triple its size in TP and quotes Aberdeen Group's John Logan that DEC may well become the TP vendor of choice in the 1990s;"),
("Kastner's $1B DEC TP revenue estimate and 'triple market share' projection both overshot reality.","Kastner's projection that DEC would more than triple its size in TP is not settled by any figures in the archive."),H]
def st(x):
    if x['study_id'] in (BM,'volume-1-appendix-career-timeline'):
        for k in x:
            for o,n in S: x[k]=(x[k] or '').replace(o,n)
table('_master_observations.csv',obs,11); table('_master_studies.csv',st,2)
table(A+'integration-wars/data/observations.csv',obs,2); table(T+'data/observations.csv',obs,3); table(T+'data/studies.csv',st,1)
table('kastner-memoir/volume-1-ch10-the-long-view-1966-2026/data/observations.csv',obs,1)
print('COMMITTED, backup '+str(B) if C else 'DRY RUN')
