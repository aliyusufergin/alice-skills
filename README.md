# Alice Skills · Codex

The Codex port of [alice-skills 0.4.7](https://github.com/aliyusufergin/alice-skills/tree/831f552ffa8fa344bc6586269310a3b95704f1e7) helps you turn a rough idea into a plan, record decisions and pick up where you left off across sessions. Use only the skills you need. Small, clear tasks may need none.

## Install

Run these commands in your terminal. Tested with Codex CLI 0.178.0.

```sh
codex plugin marketplace add aliyusufergin/alice-skills --ref codex
codex plugin add alice-skills@alice-skills
```

The [`codex` branch](https://github.com/aliyusufergin/alice-skills/tree/codex) contains the Codex plugin. The [`main` branch](https://github.com/aliyusufergin/alice-skills/tree/main) contains the Claude Code version. To install from a local copy, replace `aliyusufergin/alice-skills --ref codex` in the first command with the path to your Codex checkout.

Start a new Codex session, select `alice-skills:ask-alice` from the `$` menu and ask “Where should I start on this project?” To enable the optional reminder after compaction, review and trust the command in `/hooks`. The [Codex hooks guide](https://learn.chatgpt.com/docs/hooks) explains permissions and supported events.

The [marketplace catalog](.agents/plugins/marketplace.json) points to a single [plugin package](plugins/alice-skills/). Its [manifest](plugins/alice-skills/.codex-plugin/plugin.json) declares the skills and the compaction hook.

To uninstall, run the following commands. Your project records stay in place.

```sh
codex plugin remove alice-skills@alice-skills
codex plugin marketplace remove alice-skills
```

## Usage

| Skill | When to use it |
| --- | --- |
| `$alice-skills:clarify` | Start with a rough idea like “I want to track our family spending.” Clarify the goal and the decisions that would change the outcome. |
| `$alice-skills:survey` | Compare approaches, current guidance and common pitfalls. |
| `$alice-skills:spec` | Define the goal, scope and acceptance checks for work that spans sessions. Only you can start this skill. |
| `$alice-skills:step` | Resume approved work, verify the current state, make progress and record the next step. |
| `$alice-skills:steer` | Work out how a new request affects the scope and update the plan. |
| `$alice-skills:ask-alice` | Learn how the workflow fits together and what to do next. |
| `$alice-skills:delegate` | Other skills use this helper to coordinate agents and manage permissions for external providers. |

For example, select `$alice-skills:spec` and ask for “an offline tool that reads bank CSV files and shows monthly totals by category.” Review the draft and approve it when ready. In a later session, select `$alice-skills:step` or simply say “Continue.” If several tasks are open, name the one you want to resume.

## What carries over between sessions?

Alice replies in your language and keeps the written record in English. You can reuse existing `.work/` files in the same project.

- Each task has a `.work/<name>/` directory. `spec.md` holds the agreement, `next.md` the current state and proposed next step, `journal.md` the decisions and `done.md` the completed work. Research goes in `survey.md` when needed. Alice removes the task’s `next.md` when the work is complete.
- `.work/knowledge.md` holds project facts, verification methods and permissions. Once it exceeds 400 words, Alice moves task-specific details into separate files and leaves pointers. It adds a reminder to read the knowledge file to the project’s `AGENTS.md` or active `AGENTS.override.md`, preserving existing instructions.
- `.work/setup.md` tracks changes outside the project and how to undo them. `.work/parked.md` holds ideas for later.

**Git and privacy.** When project rules and permissions allow, `step` commits changes and records together locally. It never pushes automatically. Records can contain personal information. In a public repository, add `/.work/` to `.gitignore` before first use and check the history for any files already tracked. If Git ignores the records, Alice commits them only if they have a separate repository of their own.

## How the Codex port works

- **Skill selection.** You invoke `spec` explicitly. Until you approve the draft, `next.md` records that approval is pending. The `delegate` helper also appears in the Codex skill list.
- **Compaction.** The [hook](plugins/alice-skills/hooks/compact.py) uses Python 3. Codex’s `PreCompact` event cannot add instructions to the summary, so `step` keeps the record up to date. When `SessionStart` reports `compact` and work is open, the hook reminds Codex to reread the record. It keeps file contents and directory names out of the reminder. With the hook disabled, `step` can still read the same records.
- **Independent checks.** At milestones and at the end, a read-only `codex exec` reviews a temporary project copy. The copy helper requires Git and Python 3. Of the files in `.work/`, it includes only the active `spec.md`. A separate Codex call uses your quota. If it cannot run, Alice uses an authorized subagent when available. Otherwise, it reports that it performed a self-review.
- **Other providers.** Anthropic’s Claude Code and Google’s Antigravity CLI are optional. Sending code to either provider requires your approval for that project and purpose. Permission to review code does not cover implementation. Permission previously granted to Codex does not transfer to Claude Code. See [agent commands and limits](plugins/alice-skills/skills/delegate/references/agents.md).

## Development and testing

From a source checkout with Python 3, Git and the Codex CLI, run the following commands.

```sh
python3 -m unittest discover -s tests -v
python3 evals/run.py step-stale-handover
```

The first command checks installation in temporary Codex directories, skill registration, `spec` visibility, the hook, the review copy and the initial state of all nine scenarios. It skips the installation test if the Codex CLI is unavailable. The second command prepares a scenario in a temporary Git repository and prints the Turkish prompt and evaluation criteria.

To run a [scenario](evals/cases.json) with the installed plugin, append `--run`. For comparison, use `--run --baseline`. Both options make live Codex calls and use your quota. Compare the response and project files with the scenario criteria. When finished, you can remove the temporary project directory and the response file beside it.

[MIT license](LICENSE) · aliyusufergin
