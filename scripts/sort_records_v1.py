#!/usr/local/bin/python3
"""sort_records_v1.py - sort observations with the local model picked in local_models_v1.py: is this a forecast?

Codes: F forecast, J judgement or advice about the present, P fact about past or present, N no usable claim.
Read-only for the archive; writes JSON lines {id, c, sure} and resumes where it stopped.
  --studies ID [ID ...] | --ids FILE.json | --all      --out FILE.jsonl
"""
import argparse, csv, json, os, re, sys, time, urllib.request
from pathlib import Path
sys.dont_write_bytecode = True
import local_models_v1 as lm
csv.field_size_limit(10**9)
A = Path(__file__).resolve().parent.parent
Q = dict(type="choice", instructions='Sort this record from a history archive of computer-industry research. The year in brackets is when it was written. A label such as "forecast" is not enough by itself: the record must say what is expected. What a report "will examine" is N.', criteria={
    "F": "it makes a claim about the FUTURE as seen from the year it was written: a forecast, an expected trend, a dated plan, or a statement that something will, should or is likely to happen, succeed, fail, grow or matter later. History can later show it right or wrong.",
    "J": "an opinion, recommendation or assessment of how things stood at the time, with no claim about what will happen.",
    "P": "a fact about the past or present: a number, survey result, price, event, feature, biography, or the later outcome of an earlier forecast.",
    "N": "no usable claim: a figure caption, a table of contents line, a description of what a report will cover, a questionnaire item, or a fragment."})
def line(r):
    s = f"[{r['year_observed'] or '?'}] {r['metric_name']}: {re.sub(r'\s+', ' ', r['metric_value'])[:420]}"; n = re.sub(r"\s+", " ", re.sub(r"\[(unproven|merged|corrected)[^\]]*\]", "", r["notes"])).strip()
    return s + (f" (note: {n[:220]})" if n and not n.startswith("Validated from prepared") else "")
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--studies", nargs="+"); g.add_argument("--ids"); g.add_argument("--all", action="store_true"); p.add_argument("--out", required=True); a = p.parse_args()
    ids = set(json.load(open(a.ids))) if a.ids else set(); st = set(a.studies or []); M = lm.model("sort")
    done = {json.loads(l)["id"] for l in open(a.out)} if os.path.exists(a.out) else set()
    R = [r for r in csv.DictReader(open(A / "_master_observations.csv", encoding="utf-8-sig")) if (a.all or r["obs_id"] in ids or r["study_id"] in st) and r["obs_id"] not in done]; t = time.time(); c = {}
    with open(a.out, "a") as f:
        for i, r in enumerate(R, 1):
            b = json.dumps(dict(model=M, state=line(r), questions=dict(code=Q), keep_alive="15m")).encode(); x = json.load(urllib.request.urlopen(urllib.request.Request(f"{lm.OLLAMA}/v1/systemone", b, {"Content-Type": "application/json"}), timeout=300))["answers"]["code"]
            c[x["choice"]] = c.get(x["choice"], 0) + 1; f.write(json.dumps(dict(id=r["obs_id"], c=x["choice"], sure=round(x["probabilities"][x["choice"]], 3))) + "\n"); f.flush()
            if i % 500 == 0: print(time.strftime("%T"), i, "of", len(R), flush=True)
    print(f"{len(R)} sorted by {M}, {(time.time() - t) / max(1, len(R)):.2f} s each: {c}")
if __name__ == "__main__": main()
