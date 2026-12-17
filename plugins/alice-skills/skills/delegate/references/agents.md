# Agent commands and limits

Use the installed skill directory to resolve [snapshot.py](../scripts/snapshot.py).
Check the local CLI's flags before each new version. Keep the host's
sandbox and approval rules in force. If a required restriction isn't
available, skip that call. These commands use POSIX shell syntax.

## Prepare a review

From the working project, set `delegate_dir` to the directory containing
delegate's SKILL.md and `name` to the active work directory name.

```sh
review=$(python3 -I "$delegate_dir/scripts/snapshot.py" "$name") || exit 1
cd "$review/project" || exit 1
```

The script prints a new private directory. Keep its path for cleanup.
It copies regular tracked and unignored untracked files from disk,
including edits. It omits links, submodule contents, Git metadata and
all work records except the active spec. Check for missing or sensitive
inputs. Without Git, assemble the equivalent private copy manually.
For reading tasks without a spec, copy only required inputs instead.

Write the brief to `$review/brief` outside the copy. Include the spec
path, the three questions from step, the user-visible claims and changes
since the last check. From the original project inspect the status and
diff first, then include relevant changes, including any new files.

```sh
git status --short -uall -- . ':(exclude).work'
git diff --no-ext-diff --no-textconv --no-renames "$base" -- . ':(exclude).work'
```

Use the last reviewed commit for `base`, or summarize the initial state
if none exists. Never include private records, secrets or unrelated files
in the brief. A copy reduces inherited context. It cannot restrict reads
by absolute path. Check provider settings, project configuration, instructions
and the actual files a provider can access against consent. Omit sensitive
material or skip the handoff when that boundary cannot be enforced.

## Codex review

Use a fresh read-only Codex process in the copy with escalation off.
Set `model` to an available Codex model. This uses the user's Codex quota.
Check for additional managed tools before proceeding.

```sh
cd "$review/project" && codex exec --ephemeral --skip-git-repo-check \
  --ignore-user-config --ignore-rules --disable hooks --disable plugins --disable apps \
  --sandbox read-only -c approval_policy=never -c model_reasoning_effort=high \
  -m "$model" -o "$review/report" - < "$review/brief"
```

Use a bounded job or process timeout (for example 20 minutes). An auth,
network or sandbox failure calls for the fallback in step. Do not loosen
permissions to make the check run.

## Other providers

Only consider installed `claude` (Anthropic Claude Code) and `agy` (Google
Antigravity CLI). Check with `command -v` and inspect each CLI's help.
Use available model information (including `agy models`) to propose a
model. Confirm the actual receiving provider if a CLI uses a custom backend.
Check consent as described in [delegate](../SKILL.md) before any call.

Run in separate disposable copies. Keep an untouched baseline outside
each copy. Set `model` and `effort` to the agreed or selected values.
For Claude Code with restricted and safe modes available, read only:

```sh
cd "$review/project" && claude -p --restricted --safe-mode --strict-mcp-config \
  --no-session-persistence --model "$model" --effort "$effort" \
  --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" \
  < "$review/brief" > "$review/report"
```

For approved implementation, use the same flags with
`--tools "Read,Glob,Grep,Edit,Write" --permission-mode acceptEdits`.
Remove the spec from the writable copy and provide the relevant requirements
in the brief. Never allow shell, Git, MCP or subagent tools for these calls.

For Antigravity, run from the copy. Construct settings as JSON so paths
are escaped properly. With commands denied, supply needed evidence in the
brief. Avoid sensitive prompt text in process arguments.

```sh
cd "$review/project" || exit 1
settings=$(python3 -I -c 'import json, os
print(json.dumps({"allowNonWorkspaceAccess": False, "permissions": {
    "allow": ["read_file(" + os.getcwd() + ")"],
    "deny": ["write_file(*)", "command(*)"]}}))') || exit 1
agy -p "$(cat "$review/brief")" --model "$model" --effort "$effort" \
  --print-timeout 1200s --settings "$settings" </dev/null > "$review/report"
```

For approved implementation in the disposable copy, add `--mode accept-edits`
and replace the write denial with denials for `write_file(<absolute-copy>/.work)`
and `write_file(<absolute-copy>/.git)`. Keep commands denied and
`allowNonWorkspaceAccess` false. If these limits cannot be verified, do
the implementation locally.

## Compare and finish

Before each provider call, make an untouched copy with
`cp -R "$review/project" "$review/baseline"` inside the fresh review folder.
Afterwards, inspect `git diff --no-index --binary -- "$review/baseline" "$review/project"`
(exit 1 means differences), including new and removed files. Also compare
the original project's Git status and diff against the pre-call state.
Git may miss ignored files. Treat forbidden edits as a failed call.
Run tests yourself in the original project after applying accepted edits.
Remove only the private folders you created once all calls have stopped
and any rejected edits have been saved.
