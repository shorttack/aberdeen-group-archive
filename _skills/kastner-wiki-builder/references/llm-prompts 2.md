# LLM Prompt Templates (Tier-1 Summarization)

Used in Phase 3 for ~420 tier-1 pages.

## Common system rules
- Output plain Markdown only. No HTML beyond `<details>` blocks. No backticks around the whole response.
- Output is the *body* of a wiki page. The YAML frontmatter and `# Title` heading are added by the builder; do not include them.
- Use Obsidian wikilink syntax: `[[slug]]` or `[[slug|alias]]`. Slugs are provided in the prompt.
- Keep total length under the page's token budget.
- Cite source studies inline: `[[study-slug|Study Title]]`.
- Tone: encyclopedic, dense, no filler.

## Entity prompt

```
You are writing a wiki page for the entity "{entity_name}" (slug: {entity_id})
from a 933-study archive of Peter S. Kastner's technology industry analysis.

KNOWN FACTS:
- Type: {entity_type}
- Sector: {sector}
- Years active: {years_active}
- Status: {status}
- Successor: {successor}
- Appears in {study_count} studies, {obs_count} observations

TOP 20 OBSERVATIONS (most recent + diverse):
{top_observations_block}

RELATED ENTITIES (co-appearing in >= 3 studies):
{related_entities_block}

RELATED TECHNOLOGIES:
{related_techs_block}

Write a 200-400 word wiki page with sections:
## Summary (2-3 sentences)
## Role in the Archive (4-6 sentences synthesizing the observations above)
## Key Observations (markdown list of 5-8 most consequential, each citing its study)
## See also (wikilink list)

Constraints:
- Wikilinks to other entities, technologies, and studies wherever they appear
- End with a fenced code block containing the DuckDB SQL to find this entity's full observation set:
  ```sql
  SELECT * FROM observations WHERE entity_id = '{entity_id}';
  ```
```

## Technology prompt
Same shape, swap entity-specific fields for tech-specific (vendor, era, lifecycle).

## Study prompt

```
You are writing a wiki page for the research study "{title}" (slug: {study_id})
from Peter S. Kastner's archive.

METADATA:
- Author: {author}
- Date: {date}
- Type: {type}
- Importance: {importance} — {importance_rationale}
- Relevance: {relevance} — {relevance_rationale}
- Prescience: {prescience} — {prescience_rationale}

ABSTRACT (from source):
{abstract}

ENTITIES NAMED IN THIS STUDY ({entity_count}):
{entities_list}

TECHNOLOGIES IN THIS STUDY ({tech_count}):
{techs_list}

TOP 25 OBSERVATIONS:
{top_observations_block}

Write a 300-500 word wiki page with sections:
## Summary (3-4 sentences)
## What This Study Argued (5-8 sentences synthesizing the abstract + observations)
## Why It Matters (2-3 sentences keyed to importance/relevance/prescience)
## Key Findings (markdown list of 5-10 observations, each as a one-line bullet)
## Entities and Technologies (two bulleted wikilink lists)
## See also (wikilink list to related studies)

End with the DuckDB pointer:
  ```sql
  SELECT * FROM observations WHERE study_id = '{study_id}' ORDER BY year_observed;
  ```
```

## Volume 1 chapter prompt
Same shape as study prompt, but with extra sections:
- `## Era covered` (date range)
- `## Throughline` (the chapter's organizing argument)
- `## Cross-references` (link to prior chapter, next chapter, breadth memoir)

## Collection / theme / decade overview prompts
Same shape, smaller; emphasize what the collection contains and which 5-10 studies are most worth reading first.

## Model selection
Default: `pplx ask --model claude_sonnet_4_6`. Fall back to `gpt_5_4_mini` if rate-limited.
