#!/usr/local/bin/python3
# v5 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces merge_duplicate_studies_v4.py, which is kept unchanged.
"""merge_duplicate_studies_v5.py - v4 (2026-12-31): stamps the day it runs instead of a fixed date; otherwise the same as v3.
v3 (2026-12-30): one record per title, the deepest version; abstracts, fragments and second copies are scrapped.
Also re-points data_sources/internet_archive_links.csv and aberdeen_publications_1988_1998.csv to the kept study.
v2 adds later merges to the two alias maps (following chains) instead of stopping when they exist.
Merge studies that were made from copies of one document (Pete's ruling of 2026-12-24).

--plan is merge_plan_v1.json: for each group the study to keep, the studies to drop, the records to move and the records that repeat one.
Moved records get the next number in the kept study and take their scores along; the old number stays in legacy_obs_id or notes.
Repeats and canned sentences are dropped. Every dropped row and every folder goes to kastner-restricted-sources/retired-studies/.
alias-maps/study_alias_map_v1.csv and observation_alias_map_v1.csv say where each old id went. No master columns change.
Rule A verdicts of kept studies are recomputed. Dry-run by default; --commit backs up first.
"""
import argparse, collections, csv, datetime as dt, io, json, re, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
from apply_source_check_decisions_v1 import rule
DAY = f"{dt.date.today()}"; PRIV = Path.home() / "Repos/kastner-restricted-sources/retired-studies"
def main():
    p = argparse.ArgumentParser(); p.add_argument("--plan", required=True); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = c.R; new = {}; cut = collections.defaultdict(dict)
    P = json.load(open(a.plan)); to = {d: g["keep"] for g in P for d in g["drop"]}; same = {o: k for g in P for o, k in g["same"].items()}; mv = {o for g in P for o in g["move"]}
    def load(f):
        rows, fmt, rt = table(f.read_bytes())
        if not rt: sys.exit(f"ERROR: writing {f} would reformat other rows; nothing written")
        return rows, fmt
    def put(f, rows, fmt, n0, note=""): new[f] = out(rows, fmt); print(f"{f.name}: {n0} -> {len(rows) - 1} {note}")
    # observations
    f = R / "_master_observations.csv"; rows, fmt = load(f); h = rows[0]; o, s, nt, lg = map(h.index, ("obs_id", "study_id", "notes", "legacy_obs_id")); top = collections.Counter(); ren = {}; keep = [h]; tail = collections.defaultdict(list); ids = {r[o] for r in rows[1:]}
    miss = (mv | set(same)) - ids
    if miss or set(to) & set(to.values()): sys.exit(f"ERROR: plan does not fit the masters: {len(miss)} ids missing")
    for r in rows[1:]:
        m = re.search(r"-OBS-(\d+)$", r[o])
        if m: top[r[s]] = max(top[r[s]], int(m.group(1)))
    for r in rows[1:]:
        if r[s] not in to: keep.append(r); continue
        if r[o] in mv:
            k = to[r[s]]; top[k] += 1; q = list(r); q[o] = f"{k}-OBS-{top[k]:03d}"; q[s] = k; q[nt] = f"{r[nt]} [merged {DAY} from {r[o]}]".strip(); q[lg] = r[lg] or r[o]; ren[r[o]] = q[o]; tail[k].append(q)
        elif r[o] not in same: sys.exit(f"ERROR: {r[o]} is in a dropped study but not in the plan")
        cut[r[s]].setdefault(f.name, [h]).append(r)
    full = [h]; last = {r[s]: i for i, r in enumerate(keep)}
    for i, r in enumerate(keep[1:], 1):
        full.append(r)
        if last[r[s]] == i: full += tail.pop(r[s], [])
    if tail: sys.exit("ERROR: a kept study has no rows")
    if len({r[o] for r in full}) != len(full): sys.exit("ERROR: duplicate ids")
    put(f, full, fmt, len(rows) - 1, f"(moved {len(ren)}, dropped {len(rows) - len(full)})"); moved = collections.defaultdict(list); [moved[r[s]].append(r) for r in full if r[o] in set(ren.values())]; oh = h
    final = lambda x: ren.get(x) or (final(same[x]) if same.get(x) else ("" if x in same else x))
    # rows keyed by observation
    vals = {}
    for name in ("prescience_scores", "prescience_short_horizon"):
        f = R / f"_master_{name}.csv"; rows, fmt = load(f); h = rows[0]; o1, s1 = h.index("obs_id"), h.index("study_id"); kp = [h]; old = collections.defaultdict(list); now = collections.defaultdict(list); col = [h.index(x) for x in (("prescience_score",) if name.endswith("scores") else ("prescience_3y", "prescience_5y"))]
        for r in rows[1:]:
            old[r[s1]].append([r[x] for x in col])
            if r[s1] in to:
                cut[r[s1]].setdefault(f.name, [h]).append(list(r))
                if r[o1] not in ren: continue
                r[s1] = to[r[s1]]; r[o1] = ren[r[o1]]
            kp.append(r); now[r[s1]].append([r[x] for x in col])
        vals[name] = (old, now); put(f, kp, fmt, len(rows) - 1)
    # study links
    for name, key in (("entity_studies", "entity_id"), ("tech_studies", "tech_id"), ("player_rebuttals", None)):
        f = R / f"_master_{name}.csv"; rows, fmt = load(f); h = rows[0]; s1 = h.index("study_id"); kp = [h]; seen = set()
        for r in rows[1:]:
            if r[s1] in to: cut[r[s1]].setdefault(f.name, [h]).append(list(r)); r[s1] = to[r[s1]]
            if key and tuple(r) in seen: continue
            seen.add(tuple(r)); kp.append(r)
        put(f, kp, fmt, len(rows) - 1)
    f = R / "_prediction_outcome_links.csv"; rows, fmt = load(f); h = rows[0]; kp = [h]; seen = set()
    for r in rows[1:]:
        hit = False
        for x in ("prediction", "outcome"):
            i, j = h.index(f"{x}_obs_id"), h.index(f"{x}_study_id")
            if r[j] in to: hit = True; cut[r[j]].setdefault(f.name, [h]).append(list(r)); r[j] = to[r[j]]; r[i] = final(r[i])
        k = (r[h.index("prediction_obs_id")], r[h.index("outcome_obs_id")])
        if hit and (not all(k) or k[0] == k[1] or k in seen): continue
        seen.add(k); kp.append(r)
    put(f, kp, fmt, len(rows) - 1); nobs = collections.Counter(r[s] for r in full[1:])
    for name in ("_known_entities.csv", "_known_technologies.csv"):
        f = R / name; rows, fmt = load(f); i = rows[0].index("source_studies"); n = 0
        for r in rows[1:]:
            L = re.split(r"(\s*[;|,]\s*)", r[i])
            if any(x in to for x in L[::2]):
                sep = L[1] if len(L) > 1 else ";"; r[i] = sep.join(dict.fromkeys(to.get(x, x) for x in L[::2])); n += 1
        put(f, rows, fmt, len(rows) - 1, f"(edited {n})")
    f = R / "_collection_stats.csv"; rows, fmt = load(f); h = rows[0]; i, j = h.index("study_id"), h.index("n_observations"); kp = [h] + [r for r in rows[1:] if r[i] not in to]
    for r in kp[1:]:
        if r[i] in to.values(): r[j] = str(nobs[r[i]])
    put(f, kp, fmt, len(rows) - 1)
    # studies
    f = R / "_master_studies.csv"; rows, fmt = load(f); h = rows[0]; ix = h.index; kp = [h]; ch = collections.Counter(); verdict = {}
    num = lambda L, k: [float(v[k]) for v in L if re.fullmatch(r"-?\d+(\.\d+)?", v[k])]
    for r in rows[1:]:
        i = r[ix("study_id")]
        if i in to: cut[i][f.name] = [h, r]; continue
        if i in to.values():
            ol, nl = (vals["prescience_scores"][x].get(i, []) for x in (0, 1)); a0, b0 = rule(num(ol, 0)), rule(num(nl, 0))
            if ol != nl and r[ix("prescience")] == a0[0] and re.search("rule a", r[ix("prescience_rationale")], re.I):
                ch[f"long {a0[0]} -> {b0[0]}"] += 1; r[ix("prescience")] = b0[0]; r[ix("prescience_rationale")] = f"Rule A over {b0[2]} scored obs (Pass C v7): mean={'n/a' if b0[1] is None else format(b0[1], '.2f')} -> {b0[0]} [high>=3.5, medium>=2.0]. Recomputed {DAY} after merging copies of this study."
            os_, ns = (vals["prescience_short_horizon"][x].get(i, []) for x in (0, 1))
            for k, y in enumerate(("3y", "5y")):
                e, t = ix(f"prescience_{y}_enum"), ix(f"prescience_{y}_rationale"); a1, b1 = rule(num(os_, k)), rule(num(ns, k))
                if os_ != ns and r[e] == a1[0] and b1[1] is not None: ch[f"{y} {a1[0]} -> {b1[0]}"] += 1; r[e] = b1[0]; r[t] = f"{y} Rule A: mean={b1[1]:.2f} over {b1[2]} usable obs -> {b1[0]} [high>=3.5, medium>=2.0]. Recomputed {DAY} after merging copies of this study."
            verdict[i] = {x: r[ix(x)] for x in h}
        kp.append(r)
    put(f, kp, fmt, len(rows) - 1, str(dict(ch)))
    # study folders
    def add(q, extra):  # append rows; files with unusual formatting keep every existing byte
        b = q.read_bytes(); fr, ff, ok = table(b)
        if ok: new[q] = out(fr + extra, ff); return
        nl = "\r\n" if b"\r\n" in b else "\n"; s_ = io.StringIO(newline=""); csv.writer(s_, quoting=csv.QUOTE_ALL, lineterminator=nl).writerows(extra); new[q] = b + (b"" if b.endswith(b"\n") else nl.encode()) + s_.getvalue().encode()
    dirs = collections.defaultdict(list)
    for d in R.rglob("*"):
        if d.is_dir() and d.name in set(to) | set(to.values()) and ".git" not in d.parts and "Pete_Only" not in d.parts and ((d / "data").is_dir() or (d / "source").is_dir()): dirs[d.name].append(d)
    for k in sorted(set(to.values())):
        for d in dirs[k]:
            q = d / "data/observations.csv"
            if q.exists() and moved[k]:
                fr = table(q.read_bytes())[0]; fh = fr[0]; have = {x[fh.index("obs_id")] for x in fr[1:] if x}
                add(q, [[r[oh.index(x)] if x in oh else "" for x in fh] for r in moved[k] if r[o] not in have])
            for n, key in (("entities", "entity_id"), ("technologies", "tech_id")):
                q = d / f"data/{n}.csv"
                if not q.exists(): continue
                fr = table(q.read_bytes())[0]; fh = fr[0]; have = {x[fh.index(key)] for x in fr[1:] if x}; need = {r[oh.index(key)] for r in moved[k]} - have - {""}; M = {r[key]: r for r in c.rows(R / f"_master_{n}.csv") if r[key] in need} if need else {}
                if M: add(q, [[k if x == "study_id" else m.get(x, "") for x in fh] for m in M.values()])
            q = d / "data/studies.csv"
            if q.exists():
                b = q.read_bytes(); fr, ff, ok = table(b); fh = fr[0]
                if not ok: print("   left alone, unusual formatting:", q.relative_to(R)); continue
                for r in fr[1:]:
                    if r and r[fh.index("study_id")] == k:
                        for x in fh:
                            if x.startswith("prescience") and x in verdict[k] and r[fh.index(x)]: r[fh.index(x)] = verdict[k][x]
                if out(fr, ff) != b: new[q] = out(fr, ff)
    for name in ("internet_archive_links.csv", "aberdeen_publications_1988_1998.csv"):
        f = R / "data_sources" / name; rows, fmt = load(f); h = rows[0]; i = h.index("study_id"); n = 0
        for r in rows[1:]:
            L = [x.strip() for x in re.split(r"[;|]", r[i])]
            if any(x in to for x in L):
                r[i] = "; ".join(dict.fromkeys(to.get(x, x) for x in L)); n += 1
                if "relation" in h and r[h.index("relation")] == "source": r[h.index("relation")] = "shorter version"
        put(f, rows, fmt, len(rows) - 1, f"(re-pointed {n})")
    drops = [d for k in to for d in dirs[k]]; nosrc = [k for k in set(to.values()) if not c.text([x for x in c.sources().get(k, [])]).strip()] if False else []
    def mk(name, H, L):
        b = io.StringIO(newline=""); w = csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator="\r\n"); w.writerow(H); w.writerows(L); q = R / "alias-maps" / name
        if q.exists():
            old = list(csv.reader(io.StringIO(q.read_bytes().decode("utf-8"), newline="")))[1:]
            for r in old:  # an earlier target may itself have moved now
                if name.startswith("study"): r[1] = to.get(r[1], r[1])
                elif r[1] in mv or r[1] in same: r[1] = final(r[1])
            dup = {r[0] for r in old} & {r[0] for r in L}
            if dup: sys.exit(f"ERROR: {len(dup)} ids already in {name}")
            L[:0] = old; b = io.StringIO(newline=""); w = csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator="\r\n"); w.writerow(H); w.writerows(sorted(L))
        new[q] = b.getvalue().encode()
    mk("study_alias_map_v1.csv", ["old_study_id", "kept_study_id", "date", "reason"], [[x, y, DAY, "abstract, fragment or second copy of the kept report"] for x, y in sorted(to.items())])
    mk("observation_alias_map_v1.csv", ["old_obs_id", "new_obs_id", "disposition"], [[x, final(x), "moved" if x in ren else "repeats a kept record" if same.get(x) else "no claim, dropped"] for x in sorted(mv | set(same))])
    print("groups", len(P), "| studies dropped", len(to), "| folders to move", len(drops), "| kept studies with no folder", sum(not dirs[k] for k in set(to.values())), "| files to write", len(new))
    for k in set(to.values()):
        if not dirs[k]: print("   no folder:", k, [str(d.relative_to(R)) for x, y in to.items() if y == k for d in dirs[x]])
    if not a.commit: print("DRY-RUN"); return
    b = R.parent / "Claude-Only/backups" / f"merge_duplicate_studies_v5_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f in new:
        if f.exists(): q = b / f.relative_to(R); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, q)
    for x, y in to.items():
        dest = PRIV / x; (dest / "master_rows").mkdir(parents=True)
        for n, L in cut[x].items():
            s_ = io.StringIO(newline=""); csv.writer(s_, quoting=csv.QUOTE_ALL).writerows(L); (dest / "master_rows" / n).write_text(s_.getvalue(), encoding="utf-8", newline="")
        for i, d in enumerate(dirs[x]):
            q = dest / (d.name if not i else f"{d.name}_{d.parent.name}"); shutil.copytree(d, q)
            if sum(z.is_file() for z in q.rglob("*")) != sum(z.is_file() for z in d.rglob("*")): sys.exit(f"ERROR: copy of {d} incomplete; masters not changed")
        (dest / "RETIRED.md").write_text(f"# Merged study: {x}\n\nMerged into `{y}` on {DAY}: an abstract, fragment or second copy of the same report. The archive keeps one record per title, the deepest version.\n\n`master_rows/` holds this study's rows as they stood. Where each record went: `alias-maps/observation_alias_map_v1.csv` in the public archive.\n", encoding="utf-8")
    for f, d in new.items(): f.write_bytes(d)
    for d in drops: shutil.move(str(d), str(Path.home() / ".Trash" / f"{d.name}_{d.parent.name}_merged_{dt.datetime.now():%Y%m%d%H%M%S}"))
    print("COMMITTED; kept in", PRIV, "| backups", b)
if __name__ == "__main__": main()
