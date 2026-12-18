# Page-Size Caps

Token budget per page type. Tokens estimated as `len(text) / 4` (English heuristic). Real tokenizer counts may differ ±10%.

| Page type | Token cap | On overflow |
|---|---:|---|
| Entity tier-1 full | 1,500 | Trim obs list to 20; add DuckDB pointer |
| Entity stub | 500 | Hard truncate (rarely hit) |
| Tech tier-1 full | 1,500 | Trim obs list to 20 |
| Tech stub | 500 | Hard truncate |
| Study tier-1 full | 2,000 | Trim obs list to 25 |
| Study stub | 500 | Hard truncate |
| Volume 1 chapter | 3,500 | Trim obs list to 50 |
| Collection overview | 2,500 | Keep Dataview, trim prose |
| Theme overview | 2,500 | Same |
| Decade overview | 2,000 | Same |
| Index page | 1,500 | Same |
| AGENTS.md | 3,000 | Move detail to references files |
| chat-starter.md | 5,000 | Trim least-useful prompts |
| README.md | 2,000 | Trim |

## Enforcement
After rendering, count tokens. If over cap:
1. Apply the page-type-specific trim rule
2. Re-count; if still over, hard truncate at cap with a `<!-- TRUNCATED -->` marker
3. Log overflow event to `build_manifest.json`
