"""Restore the active handover after Codex compacts a root session."""
import json
from pathlib import Path
import sys


def has_handover(cwd):
    for folder in (cwd, *cwd.parents):
        work = folder / ".work"
        if work.is_dir() and not work.is_symlink():
            return any(
                not handover.parent.is_symlink() and not handover.is_symlink()
                and handover.is_file() for handover in work.glob("*/next.md")
            )
        if (folder / ".git").exists():
            break
    return False


def main():
    event = json.load(sys.stdin)
    if (event.get("hook_event_name") != "SessionStart" or event.get("source") != "compact"
            or event.get("agent_id") or event.get("agent_type") or not event.get("cwd")):
        return
    if has_handover(Path(event["cwd"]).resolve()):
        # Project-controlled filenames and text must not become developer instructions.
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": (
                "If resuming Alice work after compaction, identify the active .work/*/next.md "
                "from the summary and user request. Re-read .work/knowledge.md and that work's "
                "spec.md, next.md, journal.md and done.md where present. Reconcile the record "
                "with newer user decisions, unrecorded progress and running tasks in the summary. "
                "Check actual state before proceeding. Keep unrelated work separate."
            )
        }}))


if __name__ == "__main__":
    main()
