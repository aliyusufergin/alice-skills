# alice-skills

Intent-first Claude Code skills for working on code or anything else. They state what good looks like and leave the how to the model. They stay firm only at the boundaries: who may change what, and what one agent hands to the next.

```text
/clarify → /survey → /spec → /step → /step → ... → done
                               ↑
                             /steer
```

Every skill is optional. Small, clear work needs none of them.

| Skill | Purpose |
|---|---|
| `clarify` | Understand and widen the intent, asking only what matters |
| `survey` | Research the approach: current guidance, good practice and pitfalls |
| `spec` | Write the smallest spec a fresh agent can work from safely; started only by you |
| `step` | Continue the work in verified steps, keeping the next one ready |
| `steer` | Fold a new idea or change of mind into work underway |
| `ask-alice` | Map of the flow and how to explain it to the user |
| `delegate` | Hands work to subagents, and to other companies' agents where a project allows it; loaded by the other skills, not typed |

The skills hold no domain knowledge. What the work learns about its domain, including how work there is checked, goes to `.work/knowledge.md`.

Plans are rewritten as the work teaches something. The user owns intent, commitments, "not doing" and "done means". Agents own the route.

Before adding a line to a skill, ask whether the model would go wrong without it.

## Install

In Claude Code:

```text
/plugin marketplace add aliyusufergin/alice-skills
/plugin install alice-skills@alice-skills
```

## Hooks

The plugin runs a small shell script (`hooks/compact.sh`) around each compaction. When the project has work in progress in `.work/` (a `next.md` handover), it asks the summary to keep what exists only in the conversation rather than what the record already holds, and reminds the agent to re-read the record afterwards; otherwise it prints nothing. It also prints nothing when a subagent compacts, so a subagent given only part of the work (such as an independent check) is not sent to read the whole record. It needs `sh`, so on Windows it works only with Git Bash or WSL.

## Other agents

Agents covered: Codex CLI from OpenAI (command `codex`) and Antigravity CLI from Google (command `agy`); `command -v codex agy` shows which are installed.

Where a project allows it, independent checks also go to another company's coding agent installed on the machine, beside the Claude subagent: a different model misses different things, and it runs on its own quota. Claude asks once per project, since the code goes to that company, and records the answer in `.work/knowledge.md`; it then picks the model from those installed and weighs the other agent's findings itself. The commands below were tested on macOS and Linux on 2026-12-11 (Codex CLI 0.170 to 0.177, Antigravity CLI 1.5.28 to 1.5.30). Both need Claude Code's sandbox off for the call (they write to their own folders in your home directory and reach their own servers), so their own limits are the only guard.

List the installed models with `codex debug models` (skip those with `"visibility": "hide"`; the order is not strength, the descriptions say which is most capable) or `agy models` (no descriptions; the effort is part of the model id). Claude names the model it would use when it asks, so you can name another.

macOS has no `timeout` command: Antigravity takes `--print-timeout`, and a Codex run in the background that goes past its time limit is stopped by Claude.

Codex, read-only:

```sh
codex exec -s read-only -c approval_policy=never --ephemeral --skip-git-repo-check -m <model> -c model_reasoning_effort=high -o <report-file> "<brief>" </dev/null
```

`-s read-only` alone is not enough: since Codex CLI 0.174, `exec` follows the approval settings in `~/.codex/config.toml`, and with automatic review there (`approvals_reviewer = "auto_review"`) it approved its own escalation and wrote files on 0.177.3; `approval_policy=never` turns escalation off. Without `</dev/null` it waits for input. In `codex exec`, `-p` selects a profile, not the prompt.

Antigravity, read-only:

```sh
agy -p "<brief>" --model <model> --print-timeout 1200s \
  --settings '{"permissions":{"allow":["read_file(<project-dir>)"],"deny":["write_file(*)","command(*)"]}}' </dev/null
```

Without the deny rules it may edit files: an allow rule alone does not stop it. With `command(*)` denied it has no shell, so put anything it would have run (the date, `git log`, a diff) in the brief.

## Recommended setting

Add this to `~/.claude/settings.json` so that `step` can suggest compacting at the end of a step, once a session has used 150,000 tokens of context since it began or was last compacted:

```json
"totalTokensReminder": "countdown"
```

It shows the agent how many tokens are left in the context window. The setting is undocumented and may change; without it, `step` simply never suggests compacting.

## Evals

`evals/` holds scenarios for `claude plugin eval`, each run with and without the plugin:

```text
claude plugin eval . --scaffold --allow-tools Bash Write Edit
```

Compaction is not covered there; it is checked by hand with `/compact` in real sessions.

## License

MIT
