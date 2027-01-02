---
name: archival-ingest
description: >
  Add research documents to Pete Kastner's Aberdeen archive as public metadata and quote-checked claims.
  Use when asked to archive studies, ingest research files or Internet Archive finds, extract observations,
  ingest PC pricing data, or process transcripts, memoirs, employer records, AI responses, technology topics
  or DCT files. Covers duplicate checks, reading by a cheap cloud model, quotation checks, matching names to
  the masters, a dry run, and the write. Scoring, wiki and GitHub work belong to other skills.
metadata:
  version: '26'
  author: Peter S. Kastner
  repository: github.com/shorttack/aberdeen-group-archive
---

# Archival Ingest v26

Turns documents into rows in the masters. v26 (January 1, 2027) adds Pete's blind check of each scored batch. v25 (January 1, 2027) names the third version of the publications check, which also counts papers held only as an abstract. v24 names the handoff versions. v23 (January 1, 2027) names the new statistics and gate scripts. v22 (January 1, 2027) adds the held-text check, Haiku through Claude Code, a second search for claims Sol could not score, and a record of those it still could not. Run each step in order; stop at the dry run until Pete approves.

## Rules that do not bend

1. **Masters are truth.** Read their columns when the script runs; never assume a column count. Never rebuild them from `_known_*.csv`.
2. **Metadata is public; documents are not copied in.** An Internet Archive document stays at its address, which goes in `source_file` and `data_sources/internet_archive_links.csv`. Keep the downloaded file privately on the Mac: the Internet Archive can remove a page without notice.
3. **Rights travel with each source.** Metadata is CC-BY-4.0. The document's own terms go in `license`. The Internet Archive's terms allow research use; they do not transfer copyright. Adding a public address to a held study never changes the restrictions on Pete's own copy.
4. **Every claim carries exact words from the document**, checked by script. No match, no claim, unless flagged for review.
5. **No rating from memory.** New studies are `not-applicable`, "Not yet scored". Scoring needs searched, cited evidence and is a separate job (see "Scoring" below). No readable source, no score.
6. **No commit, wiki or GitHub step here.** Those wait for Pete's end of day.

## Steps

### 1. Find duplicates before paying to read

Compare full text, not titles: titles missed about 24 of the 107 duplicates in the December 2026 harvest. A SHA-1 is not enough either: a page cut out of a longer one has a new SHA-1. On January 1, 2027, 99 single abstracts looked new and were read, although their text was already inside 11 held "Abstracts" studies.

**Run the held-text check on every batch, before paying for any reading.** It needs `files.json` (`sha1`, `title`, `original_url`) and `text/{sha1}.txt` from step 2, and compares each document with every held study, the bulk "Abstracts" ones included:

```bash
/usr/local/bin/python3 ~/Archive/aberdeen-group-archive/scripts/check_held_text_v2.py check --work WORK_FOLDER
```

It writes `held_check.csv`:

| Verdict | Meaning | Action |
|---|---|---|
| held | At least half of the text is in a held study | Do not read. Mark it `repeat` of that study in `decisions.csv`, which adds its address only. |
| review | Partly held, address already listed, similar title, holds a held study's quotations, or under 40 words | Open both and decide |
| new | None of these | Go on. New to the archive does not mean it is an Aberdeen paper: error pages and menu pages also come out as new. |

To add a "held" or "review" document as a study anyway, write the reason in its `approved` column. The ingest script refuses it otherwise. Then sort each document into one of these:

| Result | Action |
|---|---|
| New, or related but different text | Read it; new study |
| Already held | Do not read. Add its address to the links file. Claims and scores stay as they are. |
| Fuller copy of a held study | Read it. It replaces the held one; see one record per title below. |
| Repeat within the batch | Keep one; record every address |
| Contents page of a held study | Add the address only |

**One record per title: the deepest version there is.** (Kastner, December 30, 2026.) When the archive or the batch holds the whole report, scrap its abstracts, contents pages, order pages, prospectuses, single sections, drafts and second copies. Do not make a study from them, and do not score them: a repeated claim gets rated twice. Compare titles, report numbers in the addresses (`08981025` is the same report in both places) and the text itself, because a longer page can still be the poorer version. A short version becomes a study only when no fuller one is known. Yearly or numbered editions are separate titles. When the fuller version arrives later, it replaces the short one: write a plan and run `scripts/merge_duplicate_studies_v5.py --plan FILE`, dry run first. Old IDs go to `alias-maps/`, and the dropped rows go to the private repo.

**The harvest folder is live.** Search jobs in other sessions keep adding files to `~/Archive/Kastner_Only/internet-archive/`. Never move, rename, edit or delete anything there, and leave its `_state` files and `ia_*` jobs alone. For each batch:

1. Copy `_manifest.csv`, and any manifest inside a subfolder such as `ibm-family/`, into the batch folder and work only from that copy, so the batch does not change while it runs.
2. Skip any file whose SHA-1 is already in `data_sources/internet_archive_links.csv`. This only saves time; the held-text check still decides what is a duplicate.
3. Skip files still being written: size changed within the last few minutes.
4. Put corrected text in the batch folder, not in the harvest folder.
5. When a later batch brings a fuller version of a held report, it replaces the held one (one record per title, above).

### 2. Prepare the text on the Mac

All text preparation runs locally and costs nothing. No model or outside service sees a document until its text has passed this step. Run scripts with `/usr/local/bin/python3`; keep the text in the batch's folder under `~/Archive/Claude-Only/work/`, never in the repo or `/tmp`.

| File | Tool on the Mac |
|---|---|
| PDF with text | PyMuPDF (`fitz`), block by block, not line by line. `pdftotext -layout` as a second opinion. |
| Scanned PDF or image | `ocrmypdf` or `tesseract`. For pages they cannot read, the `reel_read` model in `scripts/local_models_v1.py`. |
| Word, RTF, HTML | `textutil -convert txt` |
| Excel `.xlsx` | `openpyxl`. Convert old `.xls` first: `soffice --headless --convert-to xlsx`. |
| Markdown, plain text | Read as is |

1. Look for two-column pages and sidebars, and check the reading order. `columns_v1.py` in the December 2026 batch folder is the model.
2. Drop running headers, menus and page numbers. Change no words: step 4 compares every quotation with this text.
3. Record the word count. Under about 50 words for a page that shows more means the extraction failed; try the OCR row.
4. Read a sample of the text beside the original before going on.
5. OCR text needs Pete's check against the page image before a quotation from it is printed.

**What runs where**

| Step | Where |
|---|---|
| Duplicates, text, held-text check, checks, name matching, dry run, write | Mac, scripts only |
| Reading for claims (step 3) | 1Min.AI by default; it sees the document's text |
| Reading a document that must stay on the Mac | Local Qwen 3.8 (`qwen3.8:27b-mlx`) with the same prompt. In the 20-study test it found as many key points as Luna but labelled 6 key forecasts as facts and changed the meaning of 3 claims, so check every label and claim. |

Local models run one at a time. Check that no wiki build or other session is using Ollama, start long runs with `caffeinate -i`, and make them resumable.

### 3. Read

- Model: GPT-6 Luna through 1Min.AI (20-study test, December 29, 2026). About 340 documents cost $1.46. Check `scripts/local_models_v1.py` for later picks.
- Try 5 to 10 varied documents first. Fix the prompt, then run the rest. Make the run resumable and stop when credits run out.
- Ask for every field in one read: title, date, authors, study type, full/abstract/excerpt, domain, abstract, importance, relevance, companies, technologies, and claims with quotation, kind, type, company, technology, year, due date and section.
- Set a ceiling on claims by length (12, 20 or 35). Never a minimum.
- Do not ask for outcomes or whether a forecast came true.

Claim types, tied to kind:

| Kind | `observation_type` |
|---|---|
| forecast | viability-prediction |
| advice | strategic-recommendation |
| judgment | technology-assessment, competitive-assessment, market-assessment, expert-opinion |
| fact | market-data, survey-finding, benchmark-result, product-launch, corporate-action, technical-claim |

Do not create blank `actual-outcome` rows.

### 4. Check

By script: quotations word for word, numbers in the claim present in the document, authors named in the document, types allowed, no empty ratings. Send failures back once with the document. Then read at least 40 random claims against their quotations.

### 5. Match names

Order: exact name, alias maps, name without vendor or "Inc.", then `Perplexity_Reference/CANONICAL_IDS.md`. If two records share a name, use the one with more claims; on a tie, leave it unlinked. Add a company only if a claim is about it, and a technology only if it is a named product whose vendor the document gives. Name everything else in `notes`. **Read the list of proposed new names and near-matches every time.** Short names go wrong: IOS (Cisco, not Apple), PCs, COM, NT.

### 6. Dates and authors

Use what the document shows, then `data_sources/aberdeen_publications_1988_1998.csv`, then the web address. A capture date proves only the year at best; write `YYYY-01-01` and add `date-known-to-year-only` to `methodology`.

### 7. Dry run, then write

```bash
cd ~/Archive/aberdeen-group-archive
/usr/local/bin/python3 scripts/ingest_harvest_v7.py --work WORK_FOLDER --final final_ready
```

It writes the proposed rows to `WORK_FOLDER/dryrun/` and nothing else. `--final` names the folder of checked answers (default `final`). It stops if `held_check.csv` is missing, or if a new study in it is "held" or "review" without an approval.

Test the write on a fresh copy of the repo inside `~/Claude`: `--root COPY --commit`, then the statistics with `--archive COPY --commit`, then the integrity gate. **Statistics come before the gate**; otherwise the gate fails on counts that are only out of date. After Pete approves, add `--commit`, then:

```bash
cd ~/Archive/aberdeen-group-archive
/usr/local/bin/python3 scripts/check_publications_list_v3.py --ingest-map WORK_FOLDER/ingest_map.csv --commit
/usr/local/bin/python3 scripts/generate_archive_stats_v6.py --commit
/usr/local/bin/python3 scripts/audit_master_integrity_v8.py --archive . --baseline scripts/ci/master_integrity_baseline_v1.json --out ../Claude-Only/audits/ingest_$(date -u +%Y%m%dT%H%M%SZ)
```

The gate must say PASS. Then add the new studies' text to the comparison file, so the next batch is checked against them too:

```bash
/usr/local/bin/python3 scripts/check_held_text_v2.py update --work WORK_FOLDER --commit
```

The ingest script expects these files in the work folder; for local files, build the same ones:

| File | Holds |
|---|---|
| `decided.json` | One entry per document: `id`, `sha1`, date, address. For a document found anywhere but the Internet Archive, `page_url` is its real address; the license and README then name that site. |
| `decisions.csv` | One row per document: `item`, `decision` (new, repeat, better copy), `matching_study`, `repeat_of`, `title` |
| `held_check.csv` | From the held-text check |
| `final_ready/` | One checked answer per document to be added |
| `names.json` | This batch's approved name matches |

## Scoring (a separate job, after the ingest is approved)

Scripts: `~/Archive/Claude-Only/evidence_scoring_20270101/` (a copy; the original stays in `Perplexity_Only`). Copy the folder for each batch, then change the folder paths inside `om.py`, `setup.py`, `judge_v2.py`, `combine_v1.py`, `combine_v2.py` and `out_v4.py`. Calls to 1Min.AI cost money: ask Pete first.

1. Only forecasts, judgments and advice are scored. Luna writes the search queries.
2. `evid_v5.py` gathers quotations two ways at the same time: from our own searches (Luna picks, on 1Min.AI), and from **Haiku through Claude Code** (`haiku_gather_v1.py`). `verify.py` keeps a quotation only if it is on its page word for word.
3. Luna, MiniMax M3.1 Flash and Muse Ember each score every claim. The median counts when at least two gave a score.
4. A study averaging 3.5 up to 4.2 on three or more claims goes to GPT-6.2 Sol, every claim. Sol's score replaces the median.
5. **Second search**, for the claims where Sol found too little evidence: run `second_look_v1.py search`, then `second_look_v1.py ask`. Haiku searches for just those claims, told what Sol said was missing. Sol is asked again only about claims that gained a confirmed quotation. A score given now counts. If Sol declines again, the median stands; with no median either, the score is 0. There is no third look. `second_look_v1.py report` shows what changed.
6. `out_v4.py` writes the input for `scripts/apply_evidence_scores_v4.py` in the repo. **The claim's `rationale` says when Sol found too little evidence, or nothing that later events could test, with Sol's reason, and when a score came from the second look.** It stops if an answer from Sol or the second look is missing. Rows written before January 1, 2027 do not have this note. After the scores are written, run `scripts/fix_readme_scored_line_v3.py --commit` so each study's README stops saying it is unscored, then the statistics and the integrity check.
7. High is 4.2 and up, medium 3.0 and up, with at least 3 scored claims. Give new studies no 3- or 5-year score: those are frozen.

8. **Pete's blind check**, for every batch from January 1, 2027. Build the page before the scores are written to the masters, and send it to Pete:

   ```bash
   /usr/local/bin/python3 scripts/grade_claims_page_v1.py --scoring SCORING_FOLDER --batch NAME --out OUT_FOLDER
   ```

   It picks up to 30 claims, half at random and half where the models disagreed, and shows no score. Do not show Pete the key or any score for the batch first. Pete saves the file to Downloads or pastes the copied text. Then:

   ```bash
   /usr/local/bin/python3 scripts/grades_to_notes_v1.py --key OUT_FOLDER/grading_key_NAME.json --grades FILE
   ```

   Report the comparison, using the random claims to say how well the scoring agrees with Pete; the rest were chosen because they are hard. Once the new studies have wiki pages, add `--notes` to preview the comments as `kw note` pages, then `--notes --commit` to save them, and rebuild the search index. Comments stay word for word. **Pete's grades never change a score or a rating.** If Pete has not graded the batch, say so and carry on; the notes can come later.

**Haiku runs in Claude Code on Pete's plan, never by API key.** It finds evidence; it does not score. It runs web searches with its own queries and names the pages to read; the script downloads them; Haiku then picks quotations from the page text. Do not take quotations straight from its searches: Claude Code gives it addresses and a summary, so the words are often not the page's. In the second search it works the same way. It counts against the plan's 5-hour limit. The script stops when 85% of that is used and continues where it left off on the next run. 1Min.AI's own web search returned nothing for Haiku in December 2026 and January 2027.

**Close calls.** Sol's answers vary a little on borderline claims: asked the same 19 claims again with the same evidence, it changed 3. Tell Pete when one claim decides a rating. The second search applies from the first batch after January 1, 2027; that day's batch and earlier ratings were not redone.

## What each study gets

A folder in `kastner-author/` or `other-authors/` with `README.md`, `datapackage.json` (which lists the source addresses) and `data/` holding `studies`, `entities`, `technologies` and `observations`. No document text. The README says whether the full text or only an abstract was read.

- `study_id`: the first 40 characters of the title as a slug, plus the first 6 of the file's SHA-1, so the same document always gets the same ID. Leave older IDs alone.
- `obs_id`: `{study_id}-OBS-{NNN}`, continuing the study's own numbering.
- Every CSV is UTF-8 with every field quoted, backed up before a write, with row counts printed before and after.

## Where things are

- Reading, checking and sorting scripts from the December 2026 batch: `~/Archive/Perplexity_Only/ingest_luna_20261229/`
- The older package builder, `assembler.py` (v18): `~/Archive/Perplexity_Only/ingest_tools/`. It writes CC-BY-4.0 on everything; do not use it for harvested documents.
- Master columns and known traps: `Perplexity_Reference/MASTERS_NOTES.md`

## Special collections (unchanged from v20)

Five specialized types for the Kastner personal archive. Everything above applies to them too, including quotations, IDs and scoring.

#### 13.1 Transcripts of Videos

**Type code**: `transcript` | **Methodology**: `oral-history` | **Domain prefix**: `video-transcript`

**What belongs here**: Verbatim transcriptions of Kastner video recordings — conferences, interviews, panels, webinars, lectures, demos.

**Metadata additions** (in `notes` of `studies.csv`): `video_url`, `recording_format` (conference/interview/panel/webinar/lecture/demo), `transcript_source` (auto-generated/manual/ai-assisted), `duration_minutes`.

**Extraction rules:**
1. Mark Kastner's speech as first-person. Tag other speakers with `[SPEAKER: Name]`.
2. Each substantive claim becomes an observation (`expert-opinion` or `personal-recollection`).
3. Use `source_page` for timestamps (e.g., `00:04:32`).
4. Verbatim quotes in `metric_value` (up to 200 chars); longer in `notes`.

#### 13.2 Memoirs, Commentary, and Anecdotes

**Type code**: `memoir` | **Methodology**: `oral-history` | **Domain prefix**: `memoir`

**What belongs here**: First-person narratives not tied to a formal document — recollections, anecdotes, reflections, commentary.

**Metadata additions**: `era` (decade/period), `mood` (reflective/critical/celebratory/analytical), `trigger` (what prompted the memoir).

**Extraction rules:**
1. Each distinct memory/anecdote = one observation (`personal-recollection`).
2. Extract named individuals as `entity_type: person`.
3. Tag tone in `notes`: `positive`, `critical`, `neutral`, `regretful`.
4. Flag living individuals in unflattering context with `[PRIVACY-REVIEW]`.

#### 13.3 Employers Section

**Type code**: `employer-record` | **Methodology**: `document-review` or `oral-history` | **Domain prefix**: `employer/{company-id}`

**Canonical employers:**

| entity_id | entity_name | Kastner role era |
|---|---|---|
| `phi-computer-services` | PHI Computer Services | 1969-1972 |
| `wang-laboratories` | Wang Laboratories | 1969-1972 |
| `arthur-d-little` | Arthur D. Little (ADL) | 1972-1979 |
| `prime-computer` | Prime Computer | Market Planning |
| `stratus-computer` | Stratus Computer | Marketing |
| `yankee-group` | Yankee Group | Ghost writer |
| `DEC` | Digital Equipment | Marketing |
| `aberdeen-group` | Aberdeen Group | Co-founder, CRO |
| `obian-group` | Obian Group | Consulting |
| `adoptex-ai` | Adoptex.ai | Founder, COO |

**Metadata additions**: `employer_id`, `kastner_role`, `record_subtype`, `confidentiality`.

**Extraction rules:**
1. Link every record to one canonical employer.
2. Extract or infer Kastner's title/role.
3. Add `career_significance` field: `high` / `medium` / `low`.
4. For photos, create lightweight `.md` metadata files (not full CSV packages).

#### 13.4 What AI Says

**Type code**: `ai-response` | **Methodology**: `ai-dialog` | **Domain prefix**: `ai-response`

**What belongs here**: Preserved Q&A exchanges between Kastner and AI systems.

**Metadata additions**: `ai_system`, `ai_model`, `question_by`, `session_date`, `exchange_count`, `kastner_verdict`.

**Extraction rules:**
1. One observation per Q&A turn (`ai-exchange`).
2. Question text in `metric_name` (truncated 200 chars).
3. Response summary in `metric_value`; full response in `original_text.md`.
4. Flag verifiable errors with `[HALLUCINATION]` in `notes`.

#### 13.5 Topics: Technology Deep-Dives

**Type code**: `topic-analysis` | **Methodology**: `industry-analysis` | **Domain prefix**: `topic`

**Canonical topics:**

| topic_id | Topic | Era |
|---|---|---|
| `oltp` | Online Transaction Processing | 1980s-1990s |
| `commercial-benchmarks` | Commercial Benchmarks | 1985-2000 |
| `client-server` | Client-Server Computing | 1988-1998 |
| `decision-support` | Decision Support Systems | 1988-2000 |
| `application-development` | Application Development | 1990-2005 |
| `soa-bpm-edi` | SOA, BPM, and EDI | 1995-2010 |
| `e-commerce` | E-Commerce | 1995-2005 |
| `internet` | Internet and Web Technologies | 1993-2005 |
| `personal-pcs` | Personal Computers | 1980-2000 |
| `enterprise-pcs` | Enterprise PCs | 1985-2000 |

**Metadata additions**: `topic_id`, `content_origin` (kastner/outside), `kastner_role_in_topic`, `thought_leadership_score` (1-5).

**Extraction rules:**
1. Declare `content_origin`. Kastner content → `kastner_content/`; third-party → `outside_content/`.
2. Tag distinctive/contrarian positions as `topic-insight` with `confidence: high`.
3. Cross-topic links in `notes`: `cross-topic: commercial-benchmarks`.

#### 13.6 Digital Consumer Technology (DCT)

**Type code**: `dct` | **Methodology**: `market-tracking` | **Domain prefix**: `dct` | **Repo path**: `kastner-author/dct/`

**What belongs here**: Peter Kastner's 2002-2003 (and adjacent) PC retail / consumer technology tracking — weekly pricing snapshots, vendor lineups, CPU price series, shipment statistics, survey results, and accompanying weekly commentary docs. These describe the U.S. DCT (Digital Consumer Technology) market during the post-bubble PC price war era.

**Subtype field** (record in `notes` of `studies.csv`): 
- `dataset` — tabular xls/xlsx files (price tables, shipment data, surveys)
- `weekly` — doc/docx/txt commentary files pairing with a given week's data
- `aggregate` — multi-week pooled datasets (e.g., access PC Deals 2002-2003.xls)

**Metadata additions** (record in `notes` of `studies.csv`): `content_date` (ISO 8601 date or date range), `retailers_covered` (comma-separated), `vendors_covered` (comma-separated), `subtype`, `related_study_ids` (comma-separated; used to link weekly xls and weekly doc pairs by content date).

**Canonical retailer entities** (reuse these entity_ids; classify as `entity_type: company`, `sector: PC-retail`):

| entity_id | entity_name | Channel |
|---|---|---|
| `best-buy` | Best Buy (stores) | Brick-and-mortar |
| `bestbuy-com` | BestBuy.com | E-commerce |
| `circuit-city` | Circuit City (stores) | Brick-and-mortar |
| `circuitcity-com` | CircuitCity.com | E-commerce |
| `compusa` | CompUSA | Brick-and-mortar + online |
| `dell-online` | www.dell.com | Direct e-commerce |
| `hpshopping` | HP Shopping | Direct e-commerce |
| `gateway-online` | Gateway.com | Direct e-commerce |
| `sony-online` | Sony Style | Direct e-commerce |

**Canonical PCmaker entities** (reuse these entity_ids; sector `PC-manufacturing`): `dell`, `hewlett-packard`, `compaq`, `ibm`, `gateway-inc`, `sony`, `fujitsu`, `toshiba`, `alienware`, `emachines`, `vpr-matrix`, `apple-computer`.

**Extraction rules:**
1. **Dataset files (xls/xlsx):** Each distinct row/record becomes market data. Aim for aggregated observations (vendor × week, vendor × quarter, or category rollups) rather than per-SKU rows when the file exceeds 50 rows. For aggregate files (2,000+ rows), always aggregate; preserve full row-level data in `source/_raw_text.txt`.
2. **Weekly commentary docs:** Use observation_type `expert-opinion` for Kastner's market assessments. Link to the matching dataset study via `related_study_ids` (content-date match).
3. **observation_type** for price rows: `market-data`. For shipment counts: `market-data`. For survey responses: `market-data`. For Kastner commentary: `expert-opinion`.
4. **year_observed**: derive from the row's pricing date or survey date when available; fall back to study date.
5. **confidence**: `high` for sourced prices from vendor sites or published shipment data; `medium` for reported survey results; `low` for editorial interpretations.
6. **Technologies** captured from DCT files: processor generations (`intel-pentium-4`, `amd-athlon-xp`, `intel-celeron`), form factors (`desktop-pc`, `notebook-pc`, `thin-light-notebook`), OS (`windows-xp`, `windows-xp-pro`, `windows-xp-home`), optical drives (`dvd-cd-rw`).

**Repository layout:**

```
kastner-author/dct/
  {study_id}/              ← one directory per DCT study (xls or doc)
    data/...
    source/...
    ...
```

All DCT studies live in one pooled directory. Linkage between matched xls/doc pairs is via the `related_study_ids` metadata field, not directory structure.

---

### Choosing a collection

Determine collection type before processing:

1. Video transcript? → Section 13.1
2. First-person narrative? → Section 13.2
3. Associated with a canonical employer? → Section 13.3
4. AI Q&A exchange? → Section 13.4
5. Content on a canonical topic? → Section 13.5
6. DCT spreadsheet or weekly PC-deals commentary? → Section 13.6
7. None of the above? → Standard research study: the steps above

**Process once under the primary type only.** For multi-type documents, add
lightweight cross-reference entries in secondary collections — do NOT re-run
the full extraction pipeline.

**Cross-reference format:**

```csv
xref_study_id,primary_collection,primary_path,secondary_topics,notes
aberdeen-memoir-a1b2c3,memoir,output/aberdeen-memoir-a1b2c3/,"oltp,commercial-benchmarks","Cross-ref only"
```
