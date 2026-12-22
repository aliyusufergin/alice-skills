#!/bin/sh
# Keeps work recorded in .work/ intact across a compaction. Prints nothing when there is none.
# A subagent that compacts (its hook input carries agent_id) was given only what its task needs,
# such as an independent check that sees only the spec; telling it to re-read the record would undo that.
[ -t 0 ] || input=$(cat)
printf '%s' "$input" | grep -q '"agent_id"[[:space:]]*:' && exit 0
dir="${CLAUDE_PROJECT_DIR:-$PWD}"
work=""
for f in "$dir"/.work/*/next.md; do
  [ -f "$f" ] && work="$work $(basename "$(dirname "$f")")"
done
[ -z "$work" ] && exit 0
case "$1" in
  pre) echo "Work in progress is recorded in .work/ (${work# }), which the agent will re-read after this. If this session was on one of these, name it, and leave out what that record or the project's files already hold. Keep what exists only in this conversation: what the user asked, said or decided; progress made since the record was last updated; and anything still running in the background." ;;
  post) echo "This session was just compacted. Work in progress is recorded in .work/ (${work# }). If the summary names one of these as this session's work, then before continuing it re-read its spec.md, next.md, journal.md and done.md, then take from the summary what came after the record was last updated: progress and the user's words." ;;
esac
