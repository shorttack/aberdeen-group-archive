# FLORIDA press sources: retention register

Every press article, broadcast story and press-hosted report cited anywhere in `FLORIDA/` is listed here with its source metadata. Each one has a retention copy off GitHub. Built December 21, 2026 by `scripts/archive_florida_press_v1.py` (live captures and new Internet Archive captures), then `scripts/archive_florida_press_pass2_v2.py` (article text, Archive fallbacks, quotation check) and `scripts/build_florida_press_register_v2.py` (this file).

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

27 sources, cited 171 times across the FLORIDA files.

| Retention text from | Count |
|---|---|
| Live page | 19 |
| Internet Archive copy (live site blocked, paywalled or timed out) | 6 |
| Perplexity cloud fetch (Tech Monitor blocks the Mac; text only) | 2 |
| Not captured | 0 |

The Internet Archive also made fresh captures of 23 of the URLs on December 21, 2026. The rest already had older Archive copies or are Archive items themselves. The new Tech Monitor captures (P20, P21) may hold the site's bot-check page rather than the article, because the site blocks automated requests; the cloud-fetch text is the retention copy for those two.

| ID | Publication | Date | Headline | Byline | Retention text | Wayback | Cites | Same-sentence quotes matched |
|---|---|---|---|---|---|---|---|---|
| P01 | Computerworld, vol. 25, no. 37 | 1991-09-16 | [IBM turns up pressure to move to ES/9000](https://archive.org/details/computerworld2537unse/page/131/mode/1up) | Rosemary Hamilton | Live page, 5140 words | Internet Archive item | 1 | 2/2 |
| P02 | Florida Politics | 2021-03-05 | [CONNECT investigation first findings: Deloitte ran insufficient stress testing](https://floridapolitics.com/archives/409408-connect-investigation-first-findings-deloitte-ran-insufficient-stress-testing/) | Renzo Downey | Internet Archive copy, 1039 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221121102/https://floridapolitics.com/archives/409408-connect-investigation-first-findings-deloitte-ran-insufficient-stress-testing/) | 2 | — |
| P03 | Government Technology | 2010-08-12 | [Large Project Software Scare](https://www.govtech.com/magazines/gt/large-project-software-scare.html) | Tod Newcombe | Live page, 2916 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221121125/https://www.govtech.com/magazines/gt/Large-Project-Software-Scare.html) | 1 | 1/1 |
| P04 | Los Angeles Times | 1993-05-02 | [Florida Computer a 'Hurricane' of Errors](https://www.latimes.com/archives/la-xpm-1993-05-02-mn-30237-story.html) | Curt Anderson | Live page, 559 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221121154/https://www.latimes.com/archives/la-xpm-1993-05-02-mn-30237-story.html) | 28 | 0/1 |
| P05 | Los Angeles Times | 1995-04-19 | [Welfare Computer System Too Costly, State Audit Says](https://www.latimes.com/archives/la-xpm-1995-04-19-mn-56404-story.html) | Virginia Ellis | Live page, 886 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221121228/https://www.latimes.com/archives/la-xpm-1995-04-19-mn-56404-story.html) | 3 | 1/2 |
| P06 | Los Angeles Times | 1997-11-21 | [Snarled Child Support Computer Project Dies](https://www.latimes.com/archives/la-xpm-1997-nov-21-mn-56038-story.html) | Virginia Ellis | Live page, 997 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221121259/https://www.latimes.com/archives/la-xpm-1997-nov-21-mn-56038-story.html) | 3 | 0/1 |
| P07 | MassLive | 2014-06-21 | [Massachusetts Health Connector to pay $35 million to sever ties with tech contractor CGI](https://www.masslive.com/politics/2014/06/massachusetts_health_connector_3.html) | Shira Schoenberg | Internet Archive copy, 1036 words | [2022-10-06](https://web.archive.org/web/20221006090326/https://www.masslive.com/politics/2014/06/massachusetts_health_connector_3.html) | 2 | — |
| P08 | Miami Herald | 2021-03-04 | [Florida's unemployment system cursed by bad design, lax oversight, audit says](https://www.miamiherald.com/news/politics-government/state-politics/article249702448.html) | Lawrence Mower | Internet Archive copy, 1237 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221121721/https://www.miamiherald.com/news/politics-government/state-politics/article249702448.html) | 2 | — |
| P09 | WFSU News | 2021-03-08 | [Inspector General Report Injected Into Lawsuit Over Florida's Unemployment System](https://news.wfsu.org/state-news/2021-03-08/inspector-general-report-injected-into-lawsuit-over-floridas-unemployment-system) | The News Service of Florida | Live page, 975 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221121913/https://news.wfsu.org/state-news/2021-03-08/inspector-general-report-injected-into-lawsuit-over-floridas-unemployment-system) | 4 | — |
| P10 | The Daytona Beach News-Journal | 2021-03-09 | [Florida Legislature: Consulting firm Deloitte defends work on much-maligned unemployment system](https://www.news-journalonline.com/story/news/2021/03/09/consulting-firm-deloitte-defends-firms-work-floridas-much-maligned-unemployment-system/6922197002/) | Jim Turner (News Service of Florida) | Internet Archive copy, 1243 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221122221/https://www.news-journalonline.com/story/news/2021/03/09/consulting-firm-deloitte-defends-firms-work-floridas-much-maligned-unemployment-system/6922197002/) | 3 | — |
| P11 | NJ.com (NJ Advance Media) | 2020-04-08 | [N.J. unemployment claims are processed by a 40-year-old computer system as demand soars](https://www.nj.com/coronavirus/2020/04/nj-unemployment-claims-are-processed-by-a-40-year-old-computer-system-as-demand-soars.html) | Sophie Nieto-Munoz | Internet Archive copy, 1022 words | [2026-02-06](https://web.archive.org/web/20260206104309/https://www.nj.com/coronavirus/2020/04/nj-unemployment-claims-are-processed-by-a-40-year-old-computer-system-as-demand-soars.html) | 2 | — |
| P12 | St. Petersburg Times (Tampa Bay Times archive) | 1992-08-03 | [State faces fine of $5-million for food stamp errors](https://www.tampabay.com/archive/1992/08/03/state-faces-fine-of-5-million-for-food-stamp-errors/) | Times Staff Writer | Live page, 486 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221122649/https://www.tampabay.com/archive/1992/08/03/state-faces-fine-of-5-million-for-food-stamp-errors/) | 13 | — |
| P13 | St. Petersburg Times (Tampa Bay Times archive) | 1993-04-28 | [EDS wins another computer contract](https://www.tampabay.com/archive/1993/04/28/eds-wins-another-computer-contract/) | Diane Rado | Live page, 485 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221123056/https://www.tampabay.com/archive/1993/04/28/eds-wins-another-computer-contract/) | 9 | — |
| P14 | St. Petersburg Times (Tampa Bay Times archive) | 1993-08-19 | [Former HRS officials indicted](https://www.tampabay.com/archive/1993/08/19/former-hrs-officials-indicted/) | Diane Rado; Lucy Morgan | Live page, 1028 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221123452/https://www.tampabay.com/archive/1993/08/19/former-hrs-officials-indicted/) | 1 | — |
| P15 | St. Petersburg Times (Tampa Bay Times archive) | 1993-09-08 | [Media access to computer hearing denied](https://www.tampabay.com/archive/1993/09/08/media-access-to-computer-hearing-denied/) | Curt Anderson | Live page, 300 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221123902/https://www.tampabay.com/archive/1993/09/08/media-access-to-computer-hearing-denied/) | 1 | — |
| P16 | St. Petersburg Times (Tampa Bay Times archive) | 1994-05-26 | [Ex-computer chief receives a split verdict](https://www.tampabay.com/archive/1994/05/26/ex-computer-chief-receives-a-split-verdict/) | Diane Rado | Live page, 546 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221124302/https://www.tampabay.com/archive/1994/05/26/ex-computer-chief-receives-a-split-verdict/) | 4 | — |
| P17 | St. Petersburg Times (Tampa Bay Times archive) | 1995-08-16 | [Faulty computer could cost state more](https://www.tampabay.com/archive/1995/08/16/faulty-computer-could-cost-state-more/) | Diane Rado | Live page, 771 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221124659/https://www.tampabay.com/archive/1995/08/16/faulty-computer-could-cost-state-more/) | 41 | 6/6 |
| P18 | St. Petersburg Times (Tampa Bay Times archive) | 1995-09-15 | [HRS' supercomputer can't hack it, report says](https://www.tampabay.com/archive/1995/09/15/hrs-supercomputer-can-t-hack-it-report-says/) | Times Staff Writer | Live page, 379 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221125057/https://www.tampabay.com/archive/1995/09/15/hrs-supercomputer-can-t-hack-it-report-says/) | 32 | 0/1 |
| P19 | Tampa Bay Times | 2021-03-09 | [Don't blame us for unemployment failures, Deloitte tells Florida senators](https://www.tampabay.com/news/florida-politics/2021/03/09/dont-blame-us-for-unemployment-failures-deloitte-tells-florida-senators/) | Lawrence Mower | Live page, 868 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221125439/https://www.tampabay.com/news/florida-politics/2021/03/09/dont-blame-us-for-unemployment-failures-deloitte-tells-florida-senators/) | 3 | 0/1 |
| P20 | Tech Monitor (ComputerGram archive) | not shown | [IBM improves batch performance, seeks to trip up leasers with 16-model 3090 kicker](https://www.techmonitor.ai/technology/ibm_improves_batch_performance_seeks_to_trip_up_leasers_with_16_model_3090_kicker) | CBR Staff Writer | Cloud fetch (text only), 515 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221125515/https://www.techmonitor.ai/technology/ibm_improves_batch_performance_seeks_to_trip_up_leasers_with_16_model_3090_kicker) | 2 | 1/1 |
| P21 | Tech Monitor (ComputerGram archive) | 1990-09-06 | [IBMES/3 9 0](https://www.techmonitor.ai/technology/ibmes3_9_0) | CBR Staff Writer | Cloud fetch (text only), 930 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221125530/https://www.techmonitor.ai/technology/ibmes3_9_0) | 2 | 1/1 |
| P22 | The Texas Tribune | 2020-05-19 | [Texas had plans to replace its outdated unemployment system. The coronavirus pandemic hit first.](https://www.texastribune.org/2020/05/19/texas-unemployment-benefits-coronavirus/) | Clare Proctor | Live page, 5006 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221125557/https://www.texastribune.org/2020/05/19/texas-unemployment-benefits-coronavirus/) | 2 | — |
| P23 | Florida TaxWatch and Associated Industries of Florida (PDF hosted by The Capitolist) | 2024-01 | [It's Time to Reform Florida's Information Technology Procurement and Oversight](https://thecapitolist.com/wp-content/uploads/2024/01/Its-Time-to-Reform-Floridas-Information-Technology-Procurement-and-Oversight.pdf) | Florida TaxWatch / AIF | Live page, 8522 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221125623/https://thecapitolist.com/wp-content/uploads/2024/01/Its-Time-to-Reform-Floridas-Information-Technology-Procurement-and-Oversight.pdf) | 1 | 1/1 |
| P24 | The Washington Post | 2015-07-21 | [Noridian to pay $45 million to state, U.S. government for flawed exchange](https://www.washingtonpost.com/local/md-politics/noridian-to-pay-45m-to-state-us-government-for-flawed-md-exchange/2015/07/21/cb9b7028-2fd5-11e5-8353-1215475949f4_story.html) | Josh Hicks | Internet Archive copy, 814 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221125701/https://www.washingtonpost.com/local/md-politics/noridian-to-pay-45m-to-state-us-government-for-flawed-md-exchange/2015/07/21/cb9b7028-2fd5-11e5-8353-1215475949f4_story.html) | 2 | — |
| P25 | Industry Insider Florida (Government Technology) | 2024-10-22 | [Department of Children and Families Asks for $74M for IT](https://web.archive.org/web/20251010101725/https://insider.govtech.com/florida/news/department-of-children-and-families-asks-for-74m-for-it) | Katya Diaz | Live page, 519 words | cited copy is itself an Archive capture | 3 | 1/1 |
| P26 | WFTV | 2025-04-29 | [Records show Florida knew about defects in application portal for DCF benefits](https://www.wftv.com/news/9investigates/records-show-florida-knew-about-defects-application-portal-dcf-benefits/KYWKBCEGLBCXZOUIAN4F3U4SGM/) | Sabrina Maggiore | Live page, 597 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221130443/https://www.wftv.com/news/9investigates/records-show-florida-knew-about-defects-application-portal-dcf-benefits/KYWKBCEGLBCXZOUIAN4F3U4SGM/) | 2 | — |
| P27 | WUSF | 2026-06-26 | [USDA releases Florida's SNAP error rate. It comes with a $1B penalty](https://www.wusf.org/politics-issues/2026-06-26/usda-releases-florida-snap-error-rate-comes-with-penalty) | Gabriella Paul | Live page, 958 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221130526/https://www.wusf.org/politics-issues/2026-06-26/usda-releases-florida-snap-error-rate-comes-with-penalty) | 2 | — |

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
/usr/local/bin/python3 scripts/archive_florida_press_v1.py                 # dry run: lists press URLs and citation counts
/usr/local/bin/python3 scripts/archive_florida_press_v1.py --commit --wayback-save
/usr/local/bin/python3 scripts/archive_florida_press_pass2_v2.py --commit
/usr/local/bin/python3 scripts/build_florida_press_register_v2.py
```

A re-run of the capture script moves the earlier manifests to `Perplexity_Only/backups/`. It never deletes captures. New press links are picked up automatically when their host is in the script's `PRESS_HOSTS` list; add new outlets there.
