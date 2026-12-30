#!/bin/sh
# Keeps recorded work intact across a compaction. Prints nothing when there is none.
# The record is in the project's .work/, or in a Claude project's shared folder, which every
# cloud thread sees whatever folder it started in.
# A subagent that compacts (its hook input carries agent_id) was given only what its task needs,
# such as an independent check that sees only the spec; telling it to re-read the record would undo that.
[ -t 0 ] || input=$(cat)
printf '%s' "$input" | grep -q '"agent_id"[[:space:]]*:' && exit 0
# ALICE_PROJECT_FILES exists for tests/hook.sh only.
record="${ALICE_PROJECT_FILES:-/mnt/project-files}/work"
rules=" Read $(cd "$(dirname "$0")/.." && pwd)/skills/step/references/projects.md again too: it says how the record is kept in this Claude project."
[ -f "$record/knowledge.md" ] || { record="${CLAUDE_PROJECT_DIR:-$PWD}/.work"; rules=""; }
work=""
for f in "$record"/*/next.md; do
  [ -f "$f" ] && work="$work $(basename "$(dirname "$f")")"
done
[ -z "$work" ] && exit 0
case "$1" in
  pre) echo "Work in progress is recorded in $record (${work# }), which the agent will re-read after this. If this session was on one of these, name it, and leave out what that record or the project's files already hold. Keep what exists only in this conversation: what the user asked, said or decided; progress made since the record was last updated; and anything still running in the background." ;;
  post) echo "This session was just compacted. Work in progress is recorded in $record (${work# }). If the summary names one of these as this session's work, then before continuing it re-read its spec.md, next.md, journal.md and done.md, and knowledge.md beside it, then take from the summary what came after the record was last updated: progress and the user's words.$rules" ;;
esac
