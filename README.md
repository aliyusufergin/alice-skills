# Alice Skills · Antigravity

Intent-first Antigravity skills for working on code or anything else — the Antigravity port of [alice-skills 0.4.7](https://github.com/aliyusufergin/alice-skills/tree/831f552ffa8fa344bc6586269310a3b95704f1e7). They state what good looks like and leave the how to the model. They stay firm only at the boundaries: who may change what, and what one agent hands to the next.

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

Work that spans sessions keeps its record in `.work/<name>/`. The skills commit the work and its record together at each checkpoint, create `.work/knowledge.md` and add `@[knowledge](.work/knowledge.md)` to the project's `AGENTS.md` so every session loads it (past 400 words, the knowledge file keeps a one-line pointer to detail only some work needs and moves that detail to its own file in `.work/`), and list in `.work/setup.md` whatever the work installs or changes outside the project, with how to undo it. `.work/` holds what the work learns, including facts about you, so in a public repository keep it out of the project's history before a push publishes it: gitignore it, and give it a repository of its own if you want its history (this plugin's repository does both); the skills then commit the record only there.

Plans are rewritten as the work teaches something. The user owns intent, commitments, "not doing" and "done means". Agents own the route.

Before adding a line to a skill, ask whether the model would go wrong without it.

## Install

With the Antigravity CLI:

```sh
agy plugin install https://github.com/aliyusufergin/alice-skills/tree/antigravity
```

The Antigravity port lives on the [`antigravity` branch](https://github.com/aliyusufergin/alice-skills/tree/antigravity), the Claude Code version on [`main`](https://github.com/aliyusufergin/alice-skills/tree/main), and the Codex port on [`codex`](https://github.com/aliyusufergin/alice-skills/tree/codex).

Or from a local clone:

```sh
git clone -b antigravity https://github.com/aliyusufergin/alice-skills.git alice-skills-antigravity
agy plugin install ./alice-skills-antigravity
```

To uninstall (your project `.work/` records stay intact):

```sh
agy plugin uninstall alice-skills
```

## Compaction

Antigravity does not currently expose `PreCompact` or post-compaction lifecycle hooks, so this plugin ships no `hooks.json`. After `/compact`, `step` instructs the agent to re-read `.work/<name>/` (`spec.md`, `next.md`, `journal.md`, `done.md`) and take from the summary what came after the record was last updated.

## Independent checks

At milestones and at the end, `step` has a fresh Antigravity instance look for where the work falls short of its spec. A subagent started from your session carries the project's instructions and through them the knowledge file, which could fill a gap the spec leaves and hide it. So the check runs as a separate `agy -p` in a temporary copy of the project: the files git does not ignore, uncommitted changes included, and of `.work/` only the spec. The brief it gets is built from the spec, the change and what you were told, not from the knowledge file. The check uses your Antigravity quota like a subagent would. From the project directory, the block stops at the first failed step and then removes what it made:

```sh
w=$(mktemp -d "${TMPDIR:-/tmp}/check.XXXXXX") && mkdir "$w/objects" &&
o=$(cd "$(git rev-parse --git-path objects)" && pwd) &&
( export GIT_INDEX_FILE="$w/index" GIT_OBJECT_DIRECTORY="$w/objects" GIT_ALTERNATE_OBJECT_DIRECTORIES="$o" &&
  { ! git rev-parse -q --verify HEAD >/dev/null || git read-tree HEAD; } &&
  git add -A . && git rm -r -q --cached --ignore-unmatch -- .work &&
  git checkout-index -a --prefix="$w/copy/" ) &&
c="$w/copy/$(git rev-parse --show-prefix)" &&
mkdir -p "$c/.work/<name>" && cp .work/<name>/spec.md "$c/.work/<name>/" &&
{ printf '%s\n\n' "<brief>" && git status --short -- . ':(exclude).work' &&
  git diff <since-last-check> -- . ':(exclude).work'; } > "$w/brief" &&
(cd "$c" && find . | sort) > "$w/files" &&
echo "$c" || { [ -n "$w" ] && rm -rf "$w"; false; }
```

The separate index (`$w/index`, started from the last commit so that tracked files later gitignored stay in) leaves the project's staging untouched, and the separate object folder (`$w/objects`) keeps the contents of uncommitted and untracked files out of the project's `.git`. The copy has no ignored files (dependencies, build output, local data, and an ignored `AGENTS.md`), no submodule contents and no `.git`; the brief, with the status and diff, sits beside it in the private folder `$w`. Then, in the background, with the report file outside `$w`:

```sh
cd <copy> && agy -p "$(cat <folder>/brief)" --model <model> --print-timeout 1200s \
  --settings '{"allowNonWorkspaceAccess":false,"permissions":{"allow":["read_file(<copy>)"],"deny":["write_file(*)","command(*)"]}}' </dev/null > <report-file>
```

Without the deny rules it may edit files: an allow rule alone does not stop it. `"allowNonWorkspaceAccess":false` keeps it inside `<copy>`, and `command(*)` denied leaves it with no shell, so everything it needs (the status and diff) is already in `<folder>/brief`. Running nested `agy` needs network access and writes to `~/.gemini/`, so it must run outside Antigravity's terminal sandbox (expect a permission prompt). Other agents that take part in the check run in the same copy with the same brief (see below). The copy has no `.git` for the before-and-after comparison `delegate` makes around other agents, so once a checker finishes, `find <copy> -type f -newer <folder>/brief` lists files it changed or added there and `(cd <copy> && find . | sort) | diff <folder>/files -` shows files it added or removed. Once every checker has finished, `rm -rf <folder>`. Without git, copy the project leaving out `.work/` except the spec. Where the check cannot run this way, it falls back to a subagent and Antigravity tells you the check also saw the knowledge file.

## Other agents

Agents covered: Codex CLI from OpenAI (command `codex`) and Claude Code from Anthropic (command `claude`); `command -v codex claude` shows which are installed.

Where a project allows it, work also goes to another company's coding agent installed on the machine: independent checks, beside the Antigravity check and in its copy of the project, since a different model misses different things; and, off your Antigravity quota, investigation and heavy reading that return a summary, and (with Codex) implementing a step the spec defines, from a clean git tree, which returns a diff Antigravity reviews. Antigravity asks once per project, since the code goes to that company, and records the answer in `.work/knowledge.md`; it then picks the model from those installed and judges what the other agent returns itself. Both need Antigravity's terminal sandbox off for the call (they write to their own folders in your home directory and reach their own servers), so their own limits are the only guard.

List installed Codex models with `codex debug models` (skip those with `"visibility": "hide"`; the order is not strength, the descriptions say which is most capable). For Claude Code, use model aliases (`opus`, `sonnet`, `haiku`) or full model IDs with `--effort` (`low`, `medium`, `high`, `max`). Antigravity names the model it would use when it asks, so you can name another.

macOS has no `timeout` command: a background run that goes past its time limit is stopped by Antigravity.

Codex, read-only:

```sh
codex exec -s read-only -c approval_policy=never --ephemeral --skip-git-repo-check -m <model> -c model_reasoning_effort=high -o <report-file> "<brief>" </dev/null
```

`-s read-only` alone is not enough: since Codex CLI 0.174, `exec` follows the approval settings in `~/.codex/config.toml`, and with automatic review there (`approvals_reviewer = "auto_review"`) it approved its own escalation and wrote files on 0.177.3; `approval_policy=never` turns escalation off. Without `</dev/null` it waits for input. In `codex exec`, `-p` selects a profile, not the prompt.

Claude Code, read-only:

```sh
cd <copy> && claude -p --model <model> --effort <effort> --strict-mcp-config \
  --disallowedTools "Bash,PowerShell,Edit,Write,NotebookEdit,Agent" < <folder>/brief > <report-file>
```

`--disallowedTools` keeps the checker read-only even where your settings allow those tools, and `--strict-mcp-config` leaves out MCP servers, which may offer tools that write.

Codex, writing the project's files but not `.work/` or `.git/`:

```sh
codex exec -C <project-dir> -c approval_policy=never -c 'default_permissions="impl"' \
  -c 'permissions.impl={extends=":workspace",filesystem={":workspace_roots"={"."="write",".work"="read",".git"="read"}}}' \
  --ephemeral -m <model> -c model_reasoning_effort=<effort> -o <report-file> "<brief>" </dev/null
```

It can still write the temporary folders (`/tmp`, `$TMPDIR`), which builds and tests need. Without the `.git` entry it can commit, which hides its changes from `git status`.

## License

MIT
