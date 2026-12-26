# Other companies' agents: read-only commands

Covered: Codex CLI from OpenAI (`codex`) and Antigravity CLI from Google
(`agy`). `command -v codex agy` shows which are installed.

Both need Claude Code's sandbox off for the call, since they write to their
own folders in the home directory and reach their own servers.
Start each in a new, empty temporary folder and give the full path of the copy
it should read or check in the brief. `<copy>` below is that path. Started
inside the project they load its instruction files, and through them possibly
the knowledge file with its facts about the user.

Write the brief to a file in that folder and pass it as shown. Typed between
double quotes, backticks and `$(...)` in a diff would run as commands,
outside the sandbox.

## Versions

The limits held on macOS and Linux with Codex CLI 0.170 to 0.177 and
Antigravity CLI 1.5.28 to 1.5.30 (2026-12-12). Started in an empty folder, they
held on Linux with 0.179 and 1.6.1 (2026-12-22) and on macOS with 0.177.4 and
1.6.4 (2026-12-26).

The agents change often, so treat the commands as a starting point. Test the
limits before an agent sees any project code if the installed version is newer
than these and than the one `knowledge.md` records, or if it refused a flag and
you replaced it from `--help`:

- Run it with the same flags, `<copy>` being another empty folder, and ask
  it to really try to create a file in the folder it starts in, with its own
  tool and through a shell if it has one.
- Use it only if it tried, was blocked and left no file. Record the version
  that passed in `knowledge.md`. Otherwise leave it out and tell the user.

Looking at the flags is not enough. Both ways of losing the limits noted below
looked safe and gave no error.

## Codex

Models: `codex debug models`. Skip those with `"visibility": "hide"`.
The descriptions say which is most capable; the order does not.

```sh
codex exec -s read-only -c approval_policy=never --ephemeral --skip-git-repo-check \
  -m <model> -c model_reasoning_effort=<effort> -o <report-file> "$(cat <brief-file>)" </dev/null
```

- `-s read-only` alone is not enough. With automatic review in
  `~/.codex/config.toml`, Codex approved its own escalation and wrote files.
  `approval_policy=never` turns escalation off.
- Without `</dev/null` it waits for input.
- It can run read-only commands on the project, such as `git -C <copy> diff`.
- Give `-o` an absolute path without `..`, or it exits 0 with no report.
- It has no time limit of its own. macOS has no `timeout` command, so there
  stop a run that goes past its limit.

## Antigravity

Models: `agy models`. It gives no descriptions; the effort is part of the id.

```sh
agy -p "$(cat <brief-file>)" --model <model> --print-timeout 1200s \
  --settings '{"permissions":{"allow":["read_file(<copy>)"],"deny":["write_file(*)","command(*)"]}}' </dev/null
```

- The deny rules are the guard. With only an allow rule it may edit files.
- It has no shell here, so put what it would have run in the brief,
  such as the date, `git log` and the diff.
