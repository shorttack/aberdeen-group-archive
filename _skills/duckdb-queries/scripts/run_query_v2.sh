#!/usr/bin/env bash
# v2 (2027-01-01, by Claude, archive handoff): run it directly; the Perplexity bridge command is gone from the instructions. Replaces run_query.sh, which is kept unchanged.
# run_query_v2.sh — read-only DuckDB query against the Kastner archive on the Mac.
#
# Designed to be run directly on Pete's Mac mini.
# Opens kastner.duckdb strictly read-only. Pass SQL as $1, or pipe SQL on stdin.
#
# Examples:
#   bash run_query_v2.sh "SELECT COUNT(*) FROM v_studies;"
#   bash run_query_v2.sh --file QUERY.sql
#
# This script lives in the skill folder and runs from there.
set -euo pipefail

DUCKDB="${DUCKDB_BIN:-/opt/homebrew/bin/duckdb}"
DB="${KASTNER_DB:-/Users/scott/Repos/kastner-aberdeen-wiki/db/kastner.duckdb}"

if [[ ! -x "$DUCKDB" ]]; then
  echo "ERROR: duckdb CLI not found at $DUCKDB" >&2; exit 2
fi
if [[ ! -f "$DB" ]]; then
  echo "ERROR: DB not found at $DB" >&2; exit 2
fi

if [[ "${1:-}" == "--file" ]]; then
  SQLFILE="${2:?--file needs a path}"
  exec "$DUCKDB" -readonly "$DB" -c ".read $SQLFILE"
elif [[ -n "${1:-}" ]]; then
  exec "$DUCKDB" -readonly "$DB" -c "$1"
else
  # read SQL from stdin
  SQL="$(cat)"
  exec "$DUCKDB" -readonly "$DB" -c "$SQL"
fi
