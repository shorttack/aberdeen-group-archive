#!/usr/bin/env bash
# v2 (2027-01-01, by Claude, archive handoff): the leak check on GitHub also looks for Claude-Only. Replaces eod.sh, which is kept unchanged.
# kastner-eod — self-verifying end-of-day close-out for Pete Kastner's Aberdeen archive.
#
# Runs ENTIRELY on Pete's Mac. Dry-run by default; --commit to execute.
# Handles the whole ship sequence for BOTH repos and self-verifies against the
# remote so no agent round-trips are needed:
#   pull-first (catch divergence)  ->  optional release metadata bump  ->
#   commit  ->  optional tag+release (fires Zenodo)  ->  remote verify.
#
# Cost rationale: the agent authors/adjusts this once. Routine EOD = you run it,
# it prints PASS/FAIL. The agent does NOT verify step-by-step via the bridge.
#
# USAGE
#   bash eod_v2.sh                         # dry-run: prints the plan, no writes
#   bash eod_v2.sh --commit                # execute: commit + push both repos
#   bash eod_v2.sh --commit --release X.Y.Z   # also bump metadata, tag vX.Y.Z, gh release
#   bash eod_v2.sh --commit --wiki-only    # only the wiki repo
#   bash eod_v2.sh --commit --archive-only # only the archive repo
#
# FLAGS
#   --commit            actually write/commit/push (default is dry-run)
#   --release VERSION   cut a tagged GitHub release vVERSION on the archive repo,
#                       bumping .zenodo.json + CITATION.cff first (fires Zenodo)
#   --archive-only / --wiki-only   limit scope
#   --msg-archive FILE  commit-message file for the archive (default: auto)
#   --msg-wiki FILE     commit-message file for the wiki    (default: auto)
#   --no-verify         skip the remote self-verification pass
set -uo pipefail

ARCHIVE="$HOME/Desktop/Archive/aberdeen-group-archive"
WIKI="$HOME/Repos/kastner-aberdeen-wiki"
COMMIT=0; RELEASE=""; SCOPE="both"; VERIFY=1
MSG_ARCHIVE=""; MSG_WIKI=""
# banned phrases that must NOT appear in the committed public README (see kastner-github cleanup)
BANNED='confabulat|silent.loss|did not survive|partial scoring|perplexity computer|_decisions_log|data-hygiene'

while [ $# -gt 0 ]; do
  case "$1" in
    --commit) COMMIT=1;;
    --release) RELEASE="${2:-}"; shift;;
    --archive-only) SCOPE="archive";;
    --wiki-only) SCOPE="wiki";;
    --msg-archive) MSG_ARCHIVE="${2:-}"; shift;;
    --msg-wiki) MSG_WIKI="${2:-}"; shift;;
    --no-verify) VERIFY=0;;
    *) echo "unknown flag: $1"; exit 2;;
  esac; shift
done

say()  { printf '%s\n' "$*"; }
hr()   { printf '%s\n' "======================================================================"; }
run()  { if [ "$COMMIT" = 1 ]; then eval "$@"; else say "  [dry-run] $*"; fi; }

# --- interpreter pin (shared gotcha 14): pick a python that has pandas+pyarrow+duckdb ---
pick_python() {
  for p in /usr/local/bin/python3 /opt/homebrew/bin/python3 "$(command -v python3)" /usr/bin/python3; do
    [ -x "$p" ] || continue
    "$p" -c 'import pandas,pyarrow,duckdb' >/dev/null 2>&1 && { echo "$p"; return 0; }
  done
  command -v python3
}
PY="$(pick_python)"

hr; say "  KASTNER EOD  —  mode: $([ $COMMIT = 1 ] && echo COMMIT || echo DRY-RUN)  scope: $SCOPE  release: ${RELEASE:-none}"; say "  python: $PY"; hr

# ============================ metadata bump (archive) ============================
# MANDATORY part of any release: keep .zenodo.json + CITATION.cff in lockstep with
# the release version so the auto-minted Zenodo record is never stale.
bump_metadata() {
  local ver="$1" today; today="$(date +%F)"
  say ">> Bumping release metadata to v$ver (.zenodo.json, CITATION.cff)"
  if [ "$COMMIT" = 1 ]; then
    "$PY" - "$ARCHIVE" "$ver" "$today" <<'PYEOF'
import json,sys,re,pathlib
root,ver,today=sys.argv[1],sys.argv[2],sys.argv[3]
z=pathlib.Path(root)/".zenodo.json"
d=json.loads(z.read_text())
d["version"]=ver
# neutralize any legacy self-critical wording that may linger in the description
d["description"]=re.sub(r"the v9 confabulation fix","window-elapsed validation",d.get("description",""))
z.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
c=pathlib.Path(root)/"CITATION.cff"
t=c.read_text()
t=re.sub(r'(?m)^version:\s*".*?"$', f'version: "{ver}"', t)
t=re.sub(r'(?m)^date-released:\s*".*?"$', f'date-released: "{today}"', t)
t=t.replace("v9 confabulation fix","window-elapsed validation")
c.write_text(t)
print(f"   metadata set to v{ver} ({today})")
PYEOF
  else
    say "  [dry-run] would set .zenodo.json + CITATION.cff version=$ver date=$today, neutralize legacy wording"
  fi
}

# ============================ per-repo close-out ============================
close_repo() {
  local repo="$1" name="$2" msgfile="$3"
  hr; say ">> $name  ($repo)"
  [ -d "$repo/.git" ] || { say "  !! not a git repo, skipping"; return 0; }
  cd "$repo" || return 1

  say ">> pull --ff-only (catch divergence from other sessions BEFORE committing)"
  if [ "$COMMIT" = 1 ]; then
    if ! git pull --ff-only origin main 2>&1 | sed 's/^/   /'; then
      say "  !! non-fast-forward: another session advanced origin/main."
      say "     Resolve manually (git reset --soft / rebase your local commit) then re-run. HALTING this repo."
      return 3
    fi
  else
    say "  [dry-run] git pull --ff-only origin main"
  fi

  say ">> staged/working changes:"
  git status --short | grep -vE '_master_backups|_scratch_archive|\.bak|^\?\?' | sed 's/^/   /' || true
  local nchanged; nchanged="$(git status --porcelain | grep -vE '_master_backups|_scratch_archive|\.bak|^\?\?' | wc -l | tr -d ' ')"
  if [ "$nchanged" = 0 ]; then say "  nothing to commit in $name."; return 0; fi

  run "git add -A -- . ':(exclude)commit_msg_*.txt' ':(exclude)*.patch'"
  if [ -n "$msgfile" ] && [ -f "$msgfile" ]; then
    run "git commit -F '$msgfile'"
  else
    run "git commit -m 'EOD $(date +%F): $name close-out'"
  fi
  run "git push origin main"
}

# ============================ release (archive only) ============================
do_release() {
  local ver="$1"
  hr; say ">> RELEASE v$ver  (archive) — fires Zenodo webhook"
  cd "$ARCHIVE" || return 1
  run "git tag -a v$ver -m 'Aberdeen Archive v$ver'"
  run "git push origin v$ver"
  local notes="releases/RELEASE_NOTES_v$ver.md"
  if [ -f "$notes" ]; then
    run "gh release create v$ver --title 'Aberdeen Archive v$ver' --notes-file '$notes'"
  else
    say "  !! $notes not found — create release notes first, or release will use an empty body."
    run "gh release create v$ver --title 'Aberdeen Archive v$ver' --notes 'v$ver'"
  fi
}

# ============================ remote self-verification ============================
verify_remote() {
  hr; say ">> REMOTE VERIFY (reads origin/main via gh — no working-copy trust)"
  local ok=1
  # 1. committed README on the remote must be free of banned phrases
  local badrefs
  badrefs="$(gh api /repos/shorttack/aberdeen-group-archive/contents/README.md --jq '.content' 2>/dev/null | base64 --decode 2>/dev/null | grep -ciE "$BANNED")"
  if [ "${badrefs:-1}" = 0 ]; then say "  [PASS] archive README: 0 banned phrases on remote"; else say "  [FAIL] archive README: $badrefs banned phrase(s) still on remote"; ok=0; fi
  # 2. Claude-Only / Perplexity_Only / Perplexity_Reference / _decisions_log must be absent from the remote tree
  local leak
  leak="$(gh api '/repos/shorttack/aberdeen-group-archive/git/trees/main?recursive=1' --jq '.tree[].path' 2>/dev/null | grep -icE 'Claude-Only|Perplexity_Only|Perplexity_Reference|_decisions_log')"
  if [ "${leak:-1}" = 0 ]; then say "  [PASS] no Claude-Only/Perplexity_Only/Perplexity_Reference/_decisions_log on remote tree"; else say "  [FAIL] $leak private path(s) still tracked on remote"; ok=0; fi
  # 3. .zenodo.json version matches the release, if one was cut
  if [ -n "$RELEASE" ]; then
    local zver
    zver="$(gh api /repos/shorttack/aberdeen-group-archive/contents/.zenodo.json --jq '.content' 2>/dev/null | base64 --decode 2>/dev/null | "$PY" -c 'import json,sys;print(json.load(sys.stdin).get("version",""))')"
    if [ "$zver" = "$RELEASE" ]; then say "  [PASS] .zenodo.json version = $RELEASE on remote"; else say "  [FAIL] .zenodo.json version = '$zver', expected '$RELEASE'"; ok=0; fi
  fi
  # 4. wiki SETUP/USER_GUIDE free of build-tool brand names
  for f in SETUP.md USER_GUIDE.md; do
    local n
    n="$(gh api /repos/shorttack/kastner-aberdeen-wiki/contents/$f --jq '.content' 2>/dev/null | base64 --decode 2>/dev/null | grep -ciE 'perplexity|sonar')"
    if [ "${n:-1}" = 0 ]; then say "  [PASS] wiki $f: 0 brand refs on remote"; else say "  [FAIL] wiki $f: $n brand ref(s) on remote"; ok=0; fi
  done
  hr
  if [ "$ok" = 1 ]; then say "  ✅ REMOTE VERIFY PASS"; else say "  ❌ REMOTE VERIFY FAIL — inspect the [FAIL] lines above"; fi
  return $([ "$ok" = 1 ] && echo 0 || echo 1)
}

# ============================ orchestrate ============================
if [ -n "$RELEASE" ] && { [ "$SCOPE" = both ] || [ "$SCOPE" = archive ]; }; then
  bump_metadata "$RELEASE"
fi
[ "$SCOPE" != wiki ]    && close_repo "$ARCHIVE" "ARCHIVE" "$MSG_ARCHIVE"
[ "$SCOPE" != archive ] && close_repo "$WIKI" "WIKI" "$MSG_WIKI"
[ -n "$RELEASE" ] && [ "$SCOPE" != wiki ] && do_release "$RELEASE"
if [ "$VERIFY" = 1 ] && [ "$COMMIT" = 1 ]; then verify_remote; fi

hr
if [ "$COMMIT" = 1 ]; then
  say "  EOD complete. Scratch (commit_msg_*.txt, *.patch) were excluded from commits;"
  say "  remove them with:  rm -f $ARCHIVE/commit_msg_*.txt $ARCHIVE/*.patch $WIKI/commit_msg_*.txt $WIKI/*.patch"
else
  say "  DRY-RUN only. Re-run with --commit (and optionally --release X.Y.Z) to execute."
fi
hr
