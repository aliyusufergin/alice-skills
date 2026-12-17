# Agent commands and limits

Resolve [snapshot.py](../scripts/snapshot.py) relative to `delegate`'s skill directory.
Verify flags on a newly upgraded CLI before running; if a required restriction flag is rejected or unavailable, stop and tell the user rather than improvising a weaker command.
Commands below use POSIX shell syntax.

## Prepare a review snapshot

From the project directory, set `delegate_dir` to the directory containing `delegate/SKILL.md` and `name` to the active `.work/<name>` directory:

```sh
review=$(python3 -I "$delegate_dir/scripts/snapshot.py" "$name") || exit 1
cp -R "$review/project" "$review/baseline" || exit 1
```

`snapshot.py` prints a private temporary directory (`$review`) containing `$review/project`.
It copies tracked files (including tracked-then-ignored files) and non-ignored untracked files from disk with staged and unstaged edits, without touching `.git/index`, `.git/objects`, or clean filters.
It excludes `.git`, symlinks, submodules, gitignored files, and all of `.work/` except `.work/<name>/spec.md` (so `.work/knowledge.md` cannot leak even when `.work/` or `AGENTS.md`/`GEMINI.md` is tracked).
Without Git, build an equivalent temporary copy manually without `.work/` except the active spec.

Write the brief to `$review/brief` (outside `$review/project`) with data first and the review questions last:
1. Context: spec path (`.work/<name>/spec.md`), what the user was told exists, and the changes since the last check (`$base` = last reviewed commit, or initial state summary):
   ```sh
   git status --short -uall -- . ':(exclude).work'
   git diff --no-ext-diff --no-textconv --no-renames "$base" -- . ':(exclude).work'
   ```
2. The three questions from `step` anchored at the end ("Based on the spec and changes above...").

Never copy `.work/knowledge.md`, secrets, or unrelated files into the brief.

## Antigravity independent check (`agy -p`, read-only)

`agy -p` defaults to `auto` mode (auto-approves workspace edits) and reads stdin unless given `</dev/null`, so explicit deny rules and `</dev/null` are required.
Run in the background from `$review/project` with the report outside `$review/project`:

```sh
cd "$review/project" || exit 1
settings=$(python3 -I -c 'import json, os
print(json.dumps({"allowNonWorkspaceAccess": False, "permissions": {
    "allow": ["read_file(" + os.getcwd() + ")"],
    "deny": ["write_file(*)", "command(*)"]}}))') || exit 1
agy -p "$(cat "$review/brief")" --model "$model" --effort "$effort" \
  --print-timeout 1200s --settings "$settings" </dev/null > "$review/report-agy.txt"
```

`write_file(*)` also blocks `edit_file`, `"allowNonWorkspaceAccess": false` confines reads to `$review/project`, and `command(*)` denied leaves no shell (so status and diff must be in `$review/brief`).
Nested `agy -p` needs network access and `~/.gemini/`, so it runs outside Antigravity's terminal sandbox.
On hosts where OS terminal sandboxing fails, omit `--sandbox`.

Fallback when `agy -p` cannot run: invoke the bundled read-only `spec-checker` subagent (`inheritCustomizations: false`, `inheritMcp: false`, `tools: [read_file, send_message]`), which skips workspace rules and `.work/knowledge.md` auto-loading, and tell the user it ran in the live workspace rather than a stripped snapshot. If `spec-checker` is unavailable, use a standard subagent and tell the user it also saw `knowledge.md`.

## External agents covered

Only two external CLIs have tested commands here:
- `codex` — Codex CLI from OpenAI
- `claude` — Claude Code from Anthropic

Check which are installed with `command -v codex claude`.
Do not ask about or invoke uncovered agents.
Both run outside Antigravity's terminal sandbox with only their own flags as guards.

Model discovery:
- Codex: `codex debug models` (skip entries with `"visibility": "hide"`; rank by description, ignoring list order).
- Claude Code: aliases (`opus`, `sonnet`, `haiku`) or full model IDs with `--effort` (`low`, `medium`, `high`, `max`).

macOS has no `timeout` command; enforce a time limit from Antigravity's background task control.

### Codex CLI — read-only (checks and heavy reading)

```sh
cd "$review/project" && codex exec --ephemeral --skip-git-repo-check \
  --ignore-user-config --ignore-rules --disable hooks --disable plugins --disable apps \
  -s read-only -c approval_policy=never -c model_reasoning_effort="$effort" \
  -m "$model" -o "$review/report-codex.txt" - < "$review/brief"
```

`approval_policy=never` is required alongside `-s read-only`: otherwise user config (`approvals_reviewer = "auto_review"`) can auto-approve escalation and write files.
For heavy reading directly in the project directory (without a snapshot), substitute `"$project_dir"` for `"$review/project"` and keep the same read-only flags.

### Claude Code — read-only (checks)

```sh
cd "$review/project" && claude -p --restricted --safe-mode --strict-mcp-config \
  --no-session-persistence --model "$model" --effort "$effort" \
  --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" \
  --disallowedTools "Bash,PowerShell,Edit,Write,NotebookEdit,Agent" \
  < "$review/brief" > "$review/report-claude.txt"
```

`--restricted`, `--safe-mode`, `--strict-mcp-config`, `--tools`, and `--disallowedTools` keep the check read-only and skip MCP servers and user customizations.

### Codex CLI — scoped implementation (project files excluding `.work/` and `.git/`)

Run only from a clean `git status` in `"$project_dir"`:

```sh
codex exec -C "$project_dir" -c approval_policy=never -c 'default_permissions="impl"' \
  -c 'permissions.impl={extends=":workspace",filesystem={":workspace_roots"={"."="write",".work"="read",".git"="read"}}}' \
  --ephemeral -m "$model" -c model_reasoning_effort="$effort" \
  -o "$review/report-codex-impl.txt" - < "$review/brief"
```

Temporary folders (`/tmp`, `$TMPDIR`) remain writable for builds and tests; `.git` read-only prevents hidden commits; `.work` read-only protects records.

## Guard verification and cleanup

- **In a review snapshot (no `.git`):** after every checker finishes, run:
  ```sh
  git diff --no-index --binary -- "$review/baseline" "$review/project"
  ```
  Exit `0` means no files were changed, added, or removed; exit `1` means a read-only guard failed.
- **In the live project (reading or implementation):** compare `git status --short -uall` and `git diff` before and after each call (and for non-Git directories, compare a pre/post file listing and timestamps).
- **Cleanup:** run `rm -rf "$review"` only after all checkers have stopped and any rejected edits have been saved elsewhere.
