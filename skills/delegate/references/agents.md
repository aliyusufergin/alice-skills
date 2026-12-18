# Agent commands and limits

Resolve [snapshot.py](../scripts/snapshot.py) relative to `delegate`'s skill directory.
Check CLI flags after upgrades; if a required guard flag is unavailable, follow `delegate`'s stop rule. Commands use POSIX shell syntax.

## Prepare a review snapshot

From the project directory, set `delegate_dir` to `delegate`'s directory and `name` to the active `.work/<name>` directory:

```sh
review=$(python3 -I "$delegate_dir/scripts/snapshot.py" "$name") || exit 1
cp -R "$review/project" "$review/baseline" || exit 1
```

`snapshot.py` prints a private temporary directory (`$review`) containing `$review/project`.
It copies tracked files (including previously tracked files later added to `.gitignore`) and non-ignored untracked files from disk with staged and unstaged edits, without touching `.git/index`, `.git/objects`, or clean filters.
It excludes `.git`, symlinks, submodules, untracked gitignored files, and the project root's `.work/` except `.work/<name>/spec.md` (nested `.work/` fixtures stay intact; root `.work/knowledge.md` is excluded).
Without Git, assemble an equivalent temporary copy manually.

Write a data-first brief to `$review/brief` (outside `$review/project`):
1. Spec path (`.work/<name>/spec.md`), what the user was told exists, and changes since `$base` (last checked commit, or initial state summary):
   ```sh
   git status --short -uall -- . ':(exclude).work'
   git diff --no-ext-diff --no-textconv --no-renames "$base" -- . ':(exclude).work'
   ```
   For diffs approaching shell argument limits (~100 KiB), include `git diff --stat` in the brief and let the reviewer inspect changed files inside `$review/project` with `read_file`.
2. The three questions from `step` anchored at the end. Never include `.work/knowledge.md`, secrets, or unrelated files.

## Antigravity independent check (`agy -p`, read-only)

`agy -p` defaults to `auto` mode (auto-approving workspace edits and outside-workspace reads) and waits for stdin without `</dev/null`, so pin default mode with explicit deny rules:

```sh
cd "$review/project" || exit 1
settings=$(python3 -I -c 'import json, os
print(json.dumps({
    "agentMode": "",
    "toolPermission": "request-review",
    "allowNonWorkspaceAccess": False,
    "permissions": {
        "allow": ["read_file(" + os.getcwd() + ")"],
        "deny": ["write_file(*)", "command(*)", "mcp(*)"],
    },
}))') || exit 1
agy -p "$(cat "$review/brief")" --model "$model" --effort "$effort" \
  --disable-slash-commands --print-timeout 1200s \
  --settings "$settings" </dev/null > "$review/report-agy.txt"
```

This confines reads to `$review/project`, blocks `write_file`/`edit_file` and shell commands, and denies MCP tool permissions (note `--settings` does not unload globally configured MCP server definitions). Nested `agy -p` needs network access and `~/.gemini/`, so it runs outside Antigravity's terminal sandbox. If `agy -p` cannot run, use the fallback policy in `step`.

## External agents covered

Only `codex` (OpenAI Codex CLI) and `claude` (Anthropic Claude Code) have tested commands here. Check each separately for POSIX portability:

```sh
command -v codex
command -v claude
```

Both run outside Antigravity's terminal sandbox with only their own flags as guards. Their read-only flags block writes and shell execution rather than confining filesystem reads to the snapshot directory.
Model discovery: `codex debug models` (skip `"visibility": "hide"`; rank by description, not list order) and Claude aliases (`opus`, `sonnet`, `haiku`) or full IDs with `--effort` (`low`, `medium`, `high`, `max`).
macOS has no `timeout` command; enforce time limits via Antigravity's background task control.

### Codex CLI — read-only (checks and heavy reading)

```sh
cd "$review/project" && codex exec --ephemeral --skip-git-repo-check \
  --ignore-user-config --ignore-rules --disable hooks --disable plugins --disable apps \
  -s read-only -c approval_policy=never -c model_reasoning_effort="$effort" \
  -m "$model" -o "$review/report-codex.txt" - < "$review/brief"
```

`approval_policy=never` prevents user config (`approvals_reviewer = "auto_review"`) from approving write escalation.
For heavy reading directly in `"$project_dir"` (no snapshot), create `tmp=$(mktemp -d "${TMPDIR:-/tmp}/alice-task.XXXXXX")`, write the brief to `"$tmp/brief"`, run from `"$project_dir"` with `-o "$tmp/report-codex.txt" - < "$tmp/brief"`, and remove `"$tmp"` afterward.

### Claude Code — read-only (checks)

```sh
cd "$review/project" && claude -p --restricted --safe-mode --strict-mcp-config \
  --no-session-persistence --model "$model" --effort "$effort" \
  --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" \
  --disallowedTools "Bash,PowerShell,Edit,Write,NotebookEdit,Agent" \
  < "$review/brief" > "$review/report-claude.txt"
```

### Codex CLI — scoped implementation (excluding `.work/` and `.git/`)

Run only from a clean `git status` in `"$project_dir"`, with a fresh `tmp=$(mktemp -d "${TMPDIR:-/tmp}/alice-task.XXXXXX")` holding `"$tmp/brief"`:

```sh
codex exec -C "$project_dir" --ephemeral \
  --ignore-user-config --ignore-rules --disable hooks --disable plugins --disable apps \
  -c approval_policy=never -c 'default_permissions="impl"' \
  -c 'permissions.impl={extends=":workspace",filesystem={":workspace_roots"={"."="write",".work"="read",".git"="read"}}}' \
  -m "$model" -c model_reasoning_effort="$effort" \
  -o "$tmp/report-codex-impl.txt" - < "$tmp/brief"
```

Temporary folders (`/tmp`, `$TMPDIR`) remain writable for builds/tests; `.git` and `.work` stay read-only.

## Guard verification and cleanup

- **Review snapshot (no `.git`):** `git diff --no-index --binary --no-ext-diff --no-textconv -- "$review/baseline" "$review/project"` (exit `0` = untouched; non-zero = guard failure or diff error).
- **Live project (Git):** compare `git status --short -uall`, `git diff`, and `git diff --cached` before and after (note Git does not track edits inside ignored files or already-untracked file contents).
- **Non-Git directory:** compare pre/post file listings and modification timestamps.
- **Cleanup:** remove only the temporary directory you created (`rm -rf "$review"` or `rm -rf "$tmp"`) after all calls finish and any rejected edits are saved elsewhere.
