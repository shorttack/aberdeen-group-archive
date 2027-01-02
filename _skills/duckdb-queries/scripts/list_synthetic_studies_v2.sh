#!/usr/bin/env bash
# v2 (2027-01-01, by Claude, archive handoff): run it directly; the Perplexity bridge command is gone from the instructions. Replaces list_synthetic_studies.sh, which is kept unchanged.
# list_synthetic_studies_v2.sh — read-only inventory of the synthetic /
# longitudinal studies in the Kastner archive.
#
# "Synthetic" is a CONVENTION, not a stored column: the Pete/Perplexity-assembled
# studies have study_id prefix `2026-kastner-` and type `topic-analysis`. The
# "longitudinal" subset are those titled/scoped as vendor-decade arcs
# (DEC/IBM/Intel/Oracle). This script lists all of them with obs counts.
#
# Run directly on Pete's Mac (non-login shell). Opens kastner.duckdb
# strictly read-only. No writes.
#
# Usage:
#   bash list_synthetic_studies_v2.sh
#   bash list_synthetic_studies_v2.sh --longitudinal   # only the longitudinal subset
set -euo pipefail

DUCKDB="${DUCKDB_BIN:-/opt/homebrew/bin/duckdb}"
DB="${KASTNER_DB:-/Users/scott/Repos/kastner-aberdeen-wiki/db/kastner.duckdb}"

[[ -x "$DUCKDB" ]] || { echo "ERROR: duckdb CLI not found at $DUCKDB" >&2; exit 2; }
[[ -f "$DB"     ]] || { echo "ERROR: DB not found at $DB" >&2; exit 2; }

FILTER="s.study_id LIKE '2026-kastner-%'"
if [[ "${1:-}" == "--longitudinal" ]]; then
  FILTER="$FILTER AND lower(s.title) LIKE '%longitudinal%'"
fi

exec "$DUCKDB" -readonly -markdown "$DB" -c "
SELECT
  s.study_id,
  s.title,
  s.type,
  s.pub_year,
  (SELECT COUNT(*) FROM v_observations o WHERE o.study_id = s.study_id) AS obs,
  CASE WHEN lower(s.title) LIKE '%longitudinal%' THEN 'longitudinal' ELSE 'other synthetic' END AS kind
FROM v_studies s
WHERE $FILTER
ORDER BY kind, s.study_id;
"
