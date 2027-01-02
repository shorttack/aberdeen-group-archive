#!/usr/local/bin/python3
# v3 (2027-01-01, by Claude, archive handoff): the register it writes names the Claude-Only backup folder and archive_florida_press_v2.py. Replaces build_florida_press_register_v2.py, which is kept unchanged.
"""build_florida_press_register_v3.py — FLORIDA/sources/press/PRESS-REGISTER.md from the v3 manifest,
the v3 quote check and the curated metadata. Read-only on captures; writes one Markdown file."""
import csv, pathlib, re, collections
PUB = pathlib.Path.home() / "Desktop/Archive/aberdeen-group-archive/FLORIDA/sources/press"
man = {r["press_id"][:3]: r for r in csv.DictReader((PUB / "PRESS-CAPTURES-MANIFEST_v3.csv").open())}
v1 = {r["press_id"][:3]: r for r in csv.DictReader((PUB / "PRESS-CAPTURES-MANIFEST_v1.csv").open())}
cur = {r["press_id"]: r for r in csv.DictReader((PUB / "PRESS-METADATA-CURATED_v1.csv").open())}
q = list(csv.DictReader((PUB / "PRESS-QUOTES-CHECK_v3.csv").open()))
STAT = {"captured_live": "Live page", "captured_wayback": "Internet Archive copy", "captured_cloudfetch": "Cloud fetch (text only)", "thin_or_blocked": "Not captured"}

def wb(k):
    s = v1[k].get("wayback_save_request", "")
    m = re.search(r"(https://web\.archive\.org/web/\d{14}/\S+)", s)
    if m: return f"[new, Dec. 21, 2026]({m.group(1)})"
    if man[k].get("wayback_raw_url"):
        u = man[k]["wayback_raw_url"].replace("id_/", "/"); ts = re.search(r"/web/(\d{8})", u).group(1)
        return f"[{ts[:4]}-{ts[4:6]}-{ts[6:]}]({u})"
    cu = v1[k].get("wayback_closest_url", "")
    if cu:
        ts = re.search(r"/web/(\d{8})", cu).group(1); return f"[{ts[:4]}-{ts[4:6]}-{ts[6:]}]({cu.replace('http://', 'https://')})"
    if "web.archive.org/web/" in man[k]["url"]: return "cited copy is itself an Archive capture"
    if "archive.org/details/" in man[k]["url"]: return "Internet Archive item"
    return "none (save request refused)"

rows = []
for k in sorted(man):
    m, c = man[k], cur[k]
    qs = [x for x in q if x["press_id"][:3] == k and x["scope"] == "in-sentence"]
    qq = f"{sum(x['match'] in ('exact','near') for x in qs)}/{len(qs)}" if qs else "—"
    rows.append(f"| {k} | {c['publication']} | {c['print_or_pub_date'] or 'not shown'} | [{c['headline']}]({m['url']}) | {c['byline']} | {STAT.get(m['capture_status'], m['capture_status'])}, {m['article_words']} words | {wb(k)} | {m['citation_count']} | {qq} |")

cnt = collections.Counter(man[k]["capture_status"] for k in man)
text = f"""# FLORIDA press sources: retention register

Every press article, broadcast story and press-hosted report cited anywhere in `FLORIDA/` is listed here with its source metadata. Each one has a retention copy off GitHub. Built December 21, 2026 by `scripts/archive_florida_press_v2.py` (live captures and new Internet Archive captures), then `scripts/archive_florida_press_pass2_v2.py` (article text, Archive fallbacks, quotation check) and `scripts/build_florida_press_register_v3.py` (this file).

## What is kept, and where

The full captures are held off GitHub because the articles are copyrighted. They are in the private repository `shorttack/kastner-restricted-sources` (folder `florida/press-captures/<id>/`; access by request to Pete Kastner). Locally, `FLORIDA/PDFs/press/` is a git-ignored symlink to that folder. Each `<id>/` holds:

- `raw.html`: the page as served, with `headers.txt` (the HTTP response).
- `rendered.html`: the page after scripts ran, from headless Chrome.
- `page.pdf`: a print rendering of the page.
- `original.pdf`: for sources that are PDFs.
- `wayback.html`: the raw Internet Archive copy, where one was used.
- `article_cloudfetch.txt`: text from a Perplexity cloud fetch, where the site blocked the Mac.
- `article.txt`: the retention text, with a metadata header followed by the article body.

This folder holds the public record only, which is the metadata, the SHA-256 checksums and the quotation check:

- `PRESS-CAPTURES-MANIFEST_v3.csv`: one row per source. It records the URL, the HTTP status, the retrieval time, the text source, the word count, the Wayback links and a SHA-256 for every capture file.
- `PRESS-CAPTURES-MANIFEST_v1.csv`: the live-capture run log, including the Wayback save responses.
- `PRESS-METADATA-CURATED_v1.csv`: the publication, print date, headline and byline as checked by hand. It corrects the page metadata where that is wrong; for example, the Tampa Bay Times archive pages carry their 2005 digitization date.
- `PRESS-QUOTES-CHECK_v3.csv`: each quotation found in the same paragraph as a press link, tested against the captured text.

## Coverage

{len(man)} sources, cited {sum(int(man[k]['citation_count']) for k in man)} times across the FLORIDA files.

| Retention text from | Count |
|---|---|
| Live page | {cnt['captured_live']} |
| Internet Archive copy (live site blocked, paywalled or timed out) | {cnt['captured_wayback']} |
| Perplexity cloud fetch (Tech Monitor blocks the Mac; text only) | {cnt['captured_cloudfetch']} |
| Not captured | {cnt.get('thin_or_blocked', 0)} |

The Internet Archive also made fresh captures of 23 of the URLs on December 21, 2026. The rest already had older Archive copies or are Archive items themselves. The new Tech Monitor captures (P20, P21) may hold the site's bot-check page rather than the article, because the site blocks automated requests; the cloud-fetch text is the retention copy for those two.

| ID | Publication | Date | Headline | Byline | Retention text | Wayback | Cites | Same-sentence quotes matched |
|---|---|---|---|---|---|---|---|---|
""" + "\n".join(rows) + """

## Quotation check

The check took every quotation in the same paragraph as a press link and compared it with the captured text. The match is exact or near, where near means at least 85 percent token overlap; near catches bracketed edits and ellipses. A paragraph often quotes several sources, so a quotation that is not found is a lead to check, not an error. Of 128 quotations, 19 sit in the same sentence as the press link. Of those 19, 14 match exactly or near and 5 do not. On review, the 5 split into three groups.

1. Three are not press quotations. "presumably derived from the RFP/contract" is the archive's own addendum. "by no later than June 1991" is from Webster's Final Report. "flawed computer system that failed testing" is from the California State Auditor report cited in the same table cell.
2. "were neither fully independent nor adequately rigorous" is in the WFSU article, which the same paragraph also cites.
3. The fifth is a real misquote: the *Los Angeles Times*, Apr. 19, 1995 (P05). The archive prints, as the State Auditor's words, that SAWS "may never be able to accommodate the high volume of transactions and records" and that the state had "failed to set specific performance goals." The article puts only "accommodate the high volume of transactions and records" in quotation marks. "May never be able to" is the reporter's framing. "For failing to set specific performance goals" is the reporter's paraphrase, not a quotation. This appears in One Bad RFP Away (line 68) and in One Model, ledger row C13 (line 170).

The paragraph-level review found one more real misquote: WFTV, Apr. 29, 2025 (P26). The archive quotes the Deloitte contract as "more than doubles" (One Model, line 219). WFTV wrote that the state "has paid Deloitte more than double that."

The remaining paragraph-level non-matches trace to court, audit and DOAH texts already in the archive (50), to another press capture cited in the same paragraph (5), or to text that sits between unrelated quotation marks in tables and footnotes (the rest).

The two misquotes are logged for the next sweep as PENDING-CHANGES row 188. No paper was edited.

## Re-running

```bash
cd ~/Desktop/Archive/aberdeen-group-archive
/usr/local/bin/python3 scripts/archive_florida_press_v2.py                 # dry run: lists press URLs and citation counts
/usr/local/bin/python3 scripts/archive_florida_press_v2.py --commit --wayback-save
/usr/local/bin/python3 scripts/archive_florida_press_pass2_v2.py --commit
/usr/local/bin/python3 scripts/build_florida_press_register_v3.py
```

A re-run of the capture script moves the earlier manifests to `Claude-Only/backups/`. It never deletes captures. New press links are picked up automatically when their host is in the script's `PRESS_HOSTS` list; add new outlets there.
"""
(PUB / "PRESS-REGISTER.md").write_text(text)
print("wrote PRESS-REGISTER.md", len(rows), "rows")
