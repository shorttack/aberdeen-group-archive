# Decision note: cloud questions, stray copies, logs (v1)

January 1, 2027. Three decisions by Pete Kastner, following the handoff to Claude.

1. **`kw ask --cloud` uses the Claude API, model Opus** (`claude-opus-5-6`). It called Perplexity before. The key comes from the Mac Keychain. Each such question is a paid call. Plain `kw ask` still uses the local model and is free. Changed: `kw_ask.py` v8, `bin/kw` v4 and `USER_GUIDE.md` in the wiki repo; the `duckdb-queries` skill, 1.3. This replaces the older plan to use Gemini.
2. **22 stray copies removed** from `_skills/` (file names ending in " 2"). Twenty matched their originals. Two were older copies with an outdated folder name in one line.
3. **`~/Archive/logs` stays off GitHub.** It sits outside both repos, and the archive repo also ignores a top-level `logs/` folder.
