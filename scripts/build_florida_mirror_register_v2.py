#!/usr/local/bin/python3
"""build_florida_mirror_register_v2.py — FLORIDA/sources/mirrors/MIRROR-REGISTER.md from the v3 manifest, the v3
quotation check and the v1 run log (Wayback save responses). Read-only on captures; writes one Markdown file."""
import csv, pathlib, re, collections
PUB = pathlib.Path.home() / "Desktop/Archive/aberdeen-group-archive/FLORIDA/sources/mirrors"
csv.field_size_limit(10**9)
man = list(csv.DictReader((PUB / "MIRROR-CAPTURES-MANIFEST_v3.csv").open()))
v1 = {r["mirror_id"]: r for r in csv.DictReader((PUB / "MIRROR-CAPTURES-MANIFEST_v1.csv").open())}
q = list(csv.DictReader((PUB / "MIRROR-QUOTES-CHECK_v3.csv").open()))
STAT = {"captured_live_pdf": "Original PDF", "captured_live": "Live page", "captured_live_short": "Live page (portal homepage)",
        "captured_wayback": "Internet Archive copy", "captured_cloudfetch": "Cloud fetch (text only)", "thin_or_blocked": "Not captured"}
def name(r):
    s = re.sub(r"\s*—\s*mirrored:.*", "", r["sources_md_entry"]).strip()
    s = re.sub(r"\s+", " ", s)
    return (s[:110] + "…") if len(s) > 110 else s
def wb(r):
    s = v1.get(r["mirror_id"], {}).get("wayback_save_request", "")
    m = re.search(r"(https://web\.archive\.org/web/\d{14}/\S+)", s)
    if m: return f"[new, Dec. 21, 2026]({m.group(1)})"
    if r["wayback_used_url"].startswith("https://"):
        ts = re.search(r"/web/(\d{8})", r["wayback_used_url"]).group(1); return f"[{ts[:4]}-{ts[4:6]}-{ts[6:]}]({r['wayback_used_url']})"
    return "pending" if not s else "save refused"
rows = []
for r in man:
    qs = [x for x in q if x["mirror_id"] == r["mirror_id"] and x["scope"] == "in-sentence"]
    qq = f"{sum(x['match'] in ('exact', 'near') for x in qs)}/{len(qs)}" if qs else "—"
    extra = " + full report" if "report_original" in r["text_via"] else ""
    rows.append(f"| {r['mirror_id']} | [{name(r).replace('|', '/')}]({r['url']}) | `{r['intended_mirror_path'][8:]}` | {STAT[r['capture_status']]}{extra}, {int(r['text_words']):,} words | {wb(r)} | {r['citation_count']} | {qq} |")
cnt = collections.Counter(r["capture_status"] for r in man)
gone = [r for r in man if r["http_status"] in ("404", "410") or r["http_status"].startswith("000") or r["mirror_id"] == "M69"]
text = f"""# FLORIDA non-press sources: retention register (the missing "mirrored" files)

SOURCES.md says that its August 19, 2026 mirroring pass saved a full-text copy of 99 sources under `FLORIDA/sources/`. None of those files is in the repository (PENDING-CHANGES row 188(c)). The 17 press sources among them are covered by `FLORIDA/sources/press/PRESS-REGISTER.md`. This register covers the other {len(man)}, captured December 21, 2026 with the same method by these scripts:

- `scripts/archive_florida_mirrors_v1.py` made the captures, the Internet Archive fallbacks and the throttled Wayback save requests.
- `scripts/archive_florida_mirrors_pass2_v2.py` set the status, wrote the article text and ran the quotation check.
- `scripts/build_florida_mirror_register_v2.py` built this file.

## What is kept, and where

The full captures are in the private repository `shorttack/kastner-restricted-sources` (folder `florida/mirror-captures/<id>/`; access by request to Pete Kastner). Locally, `FLORIDA/PDFs/mirrors/` is a git-ignored symlink to that folder. Each `<id>/` holds:

- `original.pdf`, or `raw.html` with `headers.txt`.
- `rendered.html` and `page.pdf` for web pages.
- `wayback.html` or `wayback.pdf` where the Internet Archive copy was used.
- `report_original.pdf` where SOURCES.md links a GAO summary page, so the full report is kept as well.
- `article_cloudfetch.txt` where both the site and the Archive refused the Mac.
- `article.txt`, the retention text. Its header gives the source URL, the mirror path SOURCES.md intended, the SOURCES.md entry and the retrieval details.

Most of these are U.S. or state government works and could be published; the scholarly and commercial items cannot. All captures are kept off GitHub for now; publishing the government ones is a separate decision.

This folder holds:

- `MIRROR-CAPTURES-MANIFEST_v3.csv`: URL, HTTP status, retrieval time, status, text source, word count, Wayback links, SHA-256 and size of every file.
- `MIRROR-CAPTURES-MANIFEST_v1.csv`: the run log, with the Wayback save responses.
- `MIRROR-QUOTES-CHECK_v3.csv`: the quotation check.

## Coverage

| Retention text from | Count |
|---|---|
| Original PDF as served | {cnt['captured_live_pdf']} |
| Live page (curl, or headless Chrome where the site refused curl) | {cnt['captured_live']} |
| Live page, short by nature (portal homepage) | {cnt['captured_live_short']} |
| Internet Archive copy (live site blocked, gone or timed out) | {cnt['captured_wayback']} |
| Perplexity cloud fetch, text only (site and Archive both refused) | {cnt['captured_cloudfetch']} |
| Not captured | {cnt.get('thin_or_blocked', 0)} |

### Link rot found

- **Michigan Senate Fiscal Agency, 2003 (M77):** the live URL returns 404. The text is from the Internet Archive.
- **Florida Fiscal Portal, NSRC long-range plan (M69):** from the Mac, the host's security certificate no longer matches its name. The only Archive copy, June 9, 2023, is cut off at 1 MiB. The text is from a cloud fetch.
- **Ohio Auditor of State, SETS 1999 (M78):** the live server did not answer. The text is from the Internet Archive.

### Blocked to the Mac but recovered

GAO, Congress.gov, Justia, FindLaw, IBM Docs, HHS and mass.gov refuse plain downloads, and most load in headless Chrome. GAO PDFs download with browser-style request headers. The Archive rate-limited this session several times.

| ID | Source (SOURCES.md entry) | Intended mirror | Retention text | Wayback | Cites | Same-sentence quotes matched |
|---|---|---|---|---|---|---|
""" + "\n".join(rows) + """

## Quotation check

The check took every quotation in the same paragraph as each source link and compared it with all the captured text for that source. The match is exact, or near when at least 85 percent of the words match.

- **Totals:** 101 quotations were checked; 40 sit in the same sentence as the link.
- **Same-sentence non-matches, false alarms:** most belong to a neighboring source in the same sentence or table cell:
  - the SB 1758 analysis;
  - AIMD-97-72, not HR-97-9;
  - HRD-81-119, not IMTEC-92-29;
  - the DOAH hearing officer, not the IBM Systems Journal;
  - the DOL OIG report, not its press release.
- **"Raines Rules":** this is the memo's nickname, not a quotation from it.

Four are real problems:

1. **Ohio Auditor of State, SETS, 1999 (M78).** The Empty Center (line 147) quotes the auditor as saying SETS was designed "to meet federal guidelines with little concern for the needs of the end users." The report says SETS "primarily revolved around meeting federal mandates with a seemingly lessor concern for whether the system fully met all functional requirements" ("lessor" sic). This is a paraphrase printed as a quotation.
2. **California State Auditor 97116 (M61).** The Empty Center (line 145) quotes the auditor's "flawed computer system that failed testing." The phrase is in neither the report nor the LA Times article cited beside it (press P06). The report has a finding headed "Social Services proceeded with the project despite problems with system testing."
3. **GAO IMTEC-92-29 (M38).** The Addendum (line 81) quotes GAO as finding that HHS and USDA "generally do not provide effective oversight or monitoring, resulting in costly automated system problems." The phrase is in neither the report nor its GAO summary page. The report says the agencies "are not effectively monitoring states' efforts to develop automated systems," and its title is "Ineffective Federal Oversight Permits Costly Automated System Problems."
4. **DOL OIG Report 19-23-008-03-315 (M67).** One Bad RFP Away (line 37) and One Model (line 172) quote "did not evaluate the capability of state UI IT systems to successfully administer benefits." The report reads "ETA did not evaluate the capability of SWAs' UI IT systems to successfully administer UI benefits." The words were changed without brackets.

The paragraph-level non-matches trace to other captures (13) or to court and audit text in the archive (5). The other 14 are either quotations from the DOAH orders and the Final Report, or archive text that sits between unrelated quotation marks. All four problems are logged for the next sweep as PENDING-CHANGES row 189. No paper was edited.

## Re-running

```bash
cd ~/Desktop/Archive/aberdeen-group-archive
/usr/local/bin/python3 scripts/archive_florida_mirrors_v1.py                  # dry run: the list
/usr/local/bin/python3 scripts/archive_florida_mirrors_v1.py --commit
/usr/local/bin/python3 scripts/archive_florida_mirrors_pass2_v2.py --commit
/usr/local/bin/python3 scripts/archive_florida_mirrors_v1.py --wayback-save    # slow, throttled
/usr/local/bin/python3 scripts/build_florida_mirror_register_v2.py
```
"""
(PUB / "MIRROR-REGISTER.md").write_text(text)
print("wrote MIRROR-REGISTER.md", len(rows), "rows")
