# Alice Skills · Antigravity

Intent-first Antigravity skills for code or any other work. They state what good looks like and leave the how to Gemini, staying firm at the boundaries: who may change what, and what one agent hands the next.

```text
/alice-skills:clarify → /alice-skills:survey → /alice-skills:spec → /alice-skills:step → ... → done
                                                                         ↑
                                                               /alice-skills:steer
```

Every user-facing skill is optional; small, clear tasks need none of them.

## Components

### Skills (`skills/`)

| Skill | Invocation | Purpose |
|---|---|---|
| `clarify` | `/alice-skills:clarify` or model | Understand and widen the intent, asking only what matters |
| `survey` | `/alice-skills:survey` or model | Research current guidance, good practice, and pitfalls before planning |
| `spec` | `/alice-skills:spec` only (`disable-model-invocation: true`) | Write the smallest spec a fresh agent can work from safely; started only by you |
| `step` | `/alice-skills:step` or model | Continue multi-session work in verified steps, keeping the next one ready |
| `steer` | `/alice-skills:steer` or model | Fold a new idea or change of mind into work underway |
| `ask-alice` | `/alice-skills:ask-alice` or model | Map of the flow and how to explain it to the user |
| `delegate` | Model-only (`disable-slash-command: true`) | Loaded by other skills before hand-offs to subagents or approved external agents |

### Helper script, reference, and fallback agent

- [`skills/delegate/scripts/snapshot.py`](skills/delegate/scripts/snapshot.py) — Stdlib-only Python helper that builds a stripped temporary project copy for independent checks without touching `.git/index` or `.git/objects`.
- [`skills/delegate/references/agents.md`](skills/delegate/references/agents.md) — Single source of truth for verified read-only and scoped-write CLI commands (`agy -p`, `codex exec`, `claude -p`) and guard checks.
- [`agents/spec-checker.md`](agents/spec-checker.md) — Bundled read-only fallback subagent (`inheritCustomizations: false`, `inheritMcp: false`, `tools: [read_file, send_message]`, `mainAgent: false`, `subagent: true`) used when `agy -p` cannot run in a stripped snapshot.

## How the record works

The skills hold no domain knowledge. Multi-session work keeps its record in `.work/<name>/` (`spec.md`, `next.md`, `journal.md`, `done.md`, and optional `survey.md`), using the same layout as the Claude Code and Codex ports so sessions move cleanly across tools.

- **Project knowledge (`.work/knowledge.md`):** Created when reusable project facts (domain terms, check methods, traps, or external-agent permissions) need to be saved. On creation, the skills attach `@[knowledge](.work/knowledge.md)` to `AGENTS.md` when `AGENTS.md` exists (even if `GEMINI.md` also exists) or when neither exists, and to `GEMINI.md` when only `GEMINI.md` exists — leaving any existing `CLAUDE.md` untouched. Past 400 words (`wc -w`), task-specific detail splits into separate `.work/` files linked by a one-line pointer rather than `@[...]` imports.
- **Setup (`.work/setup.md`):** Lists changes outside project files (packages, plugin installs, cron, settings) with undo steps.
- **Parked ideas (`.work/parked.md`):** Separate work noted by `steer` without derailing the current step.
- **Public repositories:** Because `.work/` holds project and user facts, gitignore `/.work/` before pushing to a public repository; if you want record history locally, initialize `.work/.git` and `step` commits the record only there.

The user owns intent, commitments, "not doing", and "done means". Agents own the route, assumptions, and handover.

## Install

With the Antigravity CLI:

```sh
agy plugin install https://github.com/aliyusufergin/alice-skills/tree/antigravity
```

Branches of this repository: [`antigravity`](https://github.com/aliyusufergin/alice-skills/tree/antigravity) (this Antigravity plugin), [`main`](https://github.com/aliyusufergin/alice-skills/tree/main) (Claude Code), and [`codex`](https://github.com/aliyusufergin/alice-skills/tree/codex) (Codex).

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

Antigravity does not currently expose `PreCompact` or post-compaction lifecycle hooks, so this plugin ships no `hooks.json`. Before running `/compact` (or `/compact <focus>`), `step` keeps `.work/<name>/` current; after compaction, it rereads `.work/<name>/` and takes anything newer from the summary. Use `/btw` for read-only side questions when helpful to keep the main context lean.

## Independent checks and other agents

At milestones, at the end, and on risky steps, `step` runs an isolated read-only check before handover or any hard-to-reverse action:

1. `snapshot.py` creates a private temporary copy of tracked files (including previously tracked files later added to `.gitignore`) and non-ignored untracked files with uncommitted edits, while excluding `.git`, symlinks, submodules, untracked gitignored files, and the project root's `.work/` except the active `.work/<name>/spec.md`.
2. A fresh `agy -p` runs read-only inside that copy with a data-first brief (spec path, user-visible claims, status/diff first; the three review questions anchored at the end), never drawing from `.work/knowledge.md`.
3. If `agy -p` cannot run, `step` falls back to the bundled read-only `spec-checker` subagent (reporting that it ran in the live workspace rather than a stripped snapshot), or to a standard subagent if `spec-checker` is unavailable (reporting that it also saw `knowledge.md`).
4. Where the project's `.work/knowledge.md` approves them, installed external CLIs covered in [`skills/delegate/references/agents.md`](skills/delegate/references/agents.md) — **Codex CLI** (`codex`, OpenAI: read-only checks, heavy reading, and scoped implementation excluding `.work/` and `.git/`) and **Claude Code** (`claude`, Anthropic: read-only checks) — run alongside Antigravity with explicit write/execution scope guards and pre/post diff checks (note that Codex and Claude read-only flags block writes/execution rather than confining host filesystem reads). When an external agent is installed and not yet recorded in `.work/knowledge.md`, `delegate` asks once per project before the first hand-off (naming the company, covered uses, and proposed check model) and records the user's answer in `.work/knowledge.md`.

See [`skills/delegate/references/agents.md`](skills/delegate/references/agents.md) for the exact verified commands, flags, model-discovery commands, and guard checks.

## Development and testing

All validation and deterministic tests use Python 3 standard library, Git, and `agy` CLI (no external paid providers required):

- **Strict plugin validation:**
  ```sh
  agy plugin validate --strict --json .
  ```
  (Note: if a local gitignored contributor `AGENTS.md` is present at the repo root, `agy plugin validate` emits its documented multi-tool warning for root `AGENTS.md`; a clean export without root `AGENTS.md` exits `0` with `0` findings.)
- **Deterministic test suite (no live model calls or installed plugin required):**
  ```sh
  python3 -m unittest discover -s tests -v
  ```
- **Behavioral eval comparison (`agy -p`, uses Antigravity quota):**
  ```sh
  python3 evals/run.py --model gemini-4-neon --effort medium
  ```
  Pass `--prepare-only` to validate fixtures offline without invoking `agy`, `--baseline <git-ref>` (for example `--baseline 78536da`) to compare against an earlier revision in isolated temporary workspaces without touching your local plugin install, `--keep-artifacts <dir>` to inspect generated files and diffs for manual rubric review, and `--no-sandbox` only on hosts where Antigravity's OS terminal sandbox is unavailable (sandbox stays enabled by default; `--no-sandbox` disables OS-level shell command sandboxing).
- **Manifest metadata:** `plugin.json` bundles `assets/logo.svg` and starter `suggestedPrompts` for Antigravity App discoverability.

## License

MIT
