# Other companies' agents: read-only commands

Covered: Codex CLI from OpenAI (`codex`) and Antigravity CLI from Google
(`agy`). `command -v codex agy` shows which are installed.

Both need Claude Code's sandbox off for the call, since they write to their
own folders in the home directory and reach their own servers.
Run them in the project directory. If a command refuses a flag, tell the user
and leave that agent out. A guess could drop the guard.

Tested on macOS and Linux, 2026-12-11 to 2026-12-12, with Codex CLI 0.170
to 0.177 and Antigravity CLI 1.5.28 to 1.5.30.

## Codex

Models: `codex debug models`. Skip those with `"visibility": "hide"`.
The descriptions say which is most capable; the order does not.

```sh
codex exec -s read-only -c approval_policy=never --ephemeral --skip-git-repo-check \
  -m <model> -c model_reasoning_effort=<effort> -o <report-file> "<brief>" </dev/null
```

- `-s read-only` alone is not enough. With automatic review in
  `~/.codex/config.toml`, Codex approved its own escalation and wrote files.
  `approval_policy=never` turns escalation off.
- Without `</dev/null` it waits for input.
- Give `-o` an absolute path without `..`, or it exits 0 with no report.
- It has no time limit of its own. macOS has no `timeout` command, so there
  stop a run that goes past its limit.

## Antigravity

Models: `agy models`. It gives no descriptions; the effort is part of the id.

```sh
agy -p "<brief>" --model <model> --print-timeout 1200s \
  --settings '{"permissions":{"allow":["read_file(<project-dir>)"],"deny":["write_file(*)","command(*)"]}}' </dev/null
```

- The deny rules are the guard. With only an allow rule it may edit files.
- It has no shell here, so put what it would have run in the brief,
  such as the date, `git log` and the diff.
