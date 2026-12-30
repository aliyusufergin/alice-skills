#!/bin/sh
# Checks where hooks/compact.sh looks for the record. Run: sh tests/hook.sh
hook="$(cd "$(dirname "$0")/.." && pwd)/hooks/compact.sh"
tmp=$(mktemp -d) && trap 'rm -rf "$tmp"' EXIT
fail=0
run() { printf '%s' "$2" | ALICE_PROJECT_FILES="$tmp/files" CLAUDE_PROJECT_DIR="$tmp/repo" sh "$hook" "$1"; }
expect() { # name, wanted text ("" = silence), actual
  if { [ -z "$2" ] && [ -z "$3" ]; } || { [ -n "$2" ] && printf '%s' "$3" | grep -qF -- "$2"; }; then echo "ok   $1"
  else echo "FAIL $1: $3"; fail=1; fi
}
mkdir -p "$tmp/repo"
expect "no record: silent" "" "$(run post '{}')"
mkdir -p "$tmp/repo/.work/local" && : > "$tmp/repo/.work/local/next.md"
expect "no project folder: repository's record" "$tmp/repo/.work (local)" "$(run post '{}')"
expect "outside a project: no project rules" "no" "$(run post '{}' | grep -q projects.md && echo yes || echo no)"
mkdir -p "$tmp/files/work/photos"
expect "unrelated folder called work: repository's record" "$tmp/repo/.work (local)" "$(run post '{}')"
: > "$tmp/files/work/knowledge.md"
expect "nothing in progress in the folder: silent, the repository's copy is old" "" "$(run pre '{}')"
mkdir -p "$tmp/files/work/shared" "$tmp/files/work/history/shared-1/shared" && : > "$tmp/files/work/shared/next.md" && : > "$tmp/files/work/history/shared-1/shared/next.md"
expect "project folder wins, history left out" "$tmp/files/work (shared)" "$(run post '{}')"
expect "post names knowledge.md" "$tmp/files/work/knowledge.md" "$(run post '{}')"
rules=$(run post '{}' | sed -n 's/.*knowledge.md and \(.*projects.md\) again too.*/\1/p')
expect "post points to rules that exist" "yes" "$([ -f "$rules" ] && echo yes || echo "no: $rules")"
expect "pre names it too" "$tmp/files/work (shared)" "$(run pre '{}')"
expect "subagent: silent" "" "$(run post '{"agent_id": "a1"}')"
exit $fail
