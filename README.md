# alice-skills

[Install for Claude Code](#claude-code) · [Install for Codex](#codex) · [Install for Antigravity](#antigravity)

Intent-first Claude Code skills for working on code or anything else. They state what good looks like and leave the how to the model. They stay firm only at the boundaries: who may change what, and what one agent hands to the next.

```text
/clarify → /survey → /spec → /step → /step → ... → done
                               ↑
                             /steer
```

Every skill is optional. Small, clear work needs none of them.

| Skill | Purpose |
|---|---|
| `clarify` | Understand and widen the intent, asking only what matters, and say what comes next |
| `survey` | Research the approach: current guidance, good practice and pitfalls |
| `spec` | Write the smallest spec a fresh agent can work from safely; started only by you |
| `step` | Continue the work in verified steps, keeping the next one ready |
| `steer` | Fold a new idea or change of mind into work underway |
| `start` | Set up a project once, with its one-time questions in one round; loaded by `spec` and `survey`, and by `step` and `delegate` when the knowledge file lacks its answers |
| `delegate` | Hands work to subagents, and checks and reading to other companies' agents where a project allows it; loaded by the other skills, not typed |

The skills hold no domain knowledge. What the work learns about its domain, including how work there is checked, goes to `.work/knowledge.md`.

Work that spans sessions keeps its record in `.work/<name>/`. When it begins, `start` sets up the project in one round: `.work/knowledge.md`, imported by the project's `CLAUDE.md` (or its `AGENTS.md`, if that is the file it uses) so every session loads it; whether the repository is public, since `.work/` holds facts about you (this plugin's repository keeps it ignored, with a repository of its own); and other companies' agents installed here (see below). The skills then commit the work and its record together at each checkpoint (the record only in its own repository when the project ignores `.work/`), keep the knowledge file short (past 400 words, it keeps a one-line pointer to detail only some work needs and moves that detail to its own file in `.work/`), and list in `.work/setup.md` whatever the work installs or changes outside the project, with how to undo it.

Plans are rewritten as the work teaches something. The user owns intent, commitments, "not doing" and "done means". Agents own the route.

Before adding a line to a skill, ask whether the model would go wrong without it.

## Install

### Claude Code

Run these commands in Claude Code.

```text
/plugin marketplace add aliyusufergin/alice-skills
/plugin install alice-skills@alice-skills
```

### Codex

The [`codex` branch](https://github.com/aliyusufergin/alice-skills/tree/codex) packages all seven skills for Codex. Run these commands in your terminal.

```sh
codex plugin marketplace add aliyusufergin/alice-skills --ref codex
codex plugin add alice-skills@alice-skills
```

Start a new Codex session and select `$alice-skills:ask-alice` from the `$` menu. You can reuse your existing `.work/` records. For the optional compaction reminder, review and trust the hook in `/hooks`.

See the [Codex guide](https://github.com/aliyusufergin/alice-skills/blob/codex/README.md) for project instructions, hooks and independent checks.

### Antigravity

The [`antigravity` branch](https://github.com/aliyusufergin/alice-skills/tree/antigravity) packages all seven skills for Antigravity. Run this command in your terminal.

```sh
agy plugin install https://github.com/aliyusufergin/alice-skills/tree/antigravity
```

You can reuse your existing `.work/` records. See the [Antigravity guide](https://github.com/aliyusufergin/alice-skills/blob/antigravity/README.md) for compaction, independent checks and other agents. The sections below cover Claude Code.

## Hooks

The plugin runs a small shell script (`hooks/compact.sh`) around each compaction. When the project has work in progress in `.work/` (a `next.md` handover), it asks the summary to keep what exists only in the conversation rather than what the record already holds, and reminds the agent to re-read the record afterwards; otherwise it prints nothing. It also prints nothing when a subagent compacts, so a subagent given only part of the work (such as an independent check) is not sent to read the whole record. That silence needs Claude Code 2.1.323 or later, the first version whose compaction hooks receive the subagent's `agent_id`; before it, a compacting subagent is also told to re-read the record. It needs `sh`, so on Windows it works only with Git Bash or WSL.

## Independent checks

Before a spec is shown to you, at milestones, at risky steps, before anything hard to undo and at the end, the plugin's own `checker` agent looks at the work with fresh eyes. It starts without your `CLAUDE.md` or `AGENTS.md` and the knowledge file (`omitClaudeMd`), since what they say could fill a gap in the spec and hide it, and it gets only the spec, the changes, what you were told and how to run the work. It can run the tests and reproduce a fault. It has no edit tools and is told to leave the project as it found it, but it does have a shell, so Claude compares the project's Git state before and after. It can still open any file in the project; its instructions, not a barrier, keep it out of the rest of `.work/`. It needs Claude Code 2.1.271 or later; before that it also sees the knowledge file, as does the ordinary subagent Claude falls back to, and tells you about, when `checker` fails.

## Other agents

If Codex CLI (OpenAI) or Antigravity CLI (Google) is installed, Claude can also have it check the same work, since a different model misses different things, and for heavy reading that would use your Claude quota. This sends the project's code to that company. `start` asks you about each agent and records your answer in `.work/knowledge.md`; without a yes, none is used, and with one, it joins every check. They only read: Claude does the implementing. They start outside the project, so its instruction files and the knowledge file don't load by themselves. Antigravity cannot run anything. The commands, their limits and the versions they were tested with are in [`agents.md`](skills/delegate/references/agents.md).

## Recommended setting

Add this to `~/.claude/settings.json` so that `step` can suggest compacting at the end of a step, once a session has used more than 150,000 tokens of context since it began or was last compacted:

```json
"totalTokensReminder": "countdown"
```

It shows the agent how many tokens are left in the context window. The setting is undocumented and may change; without it, `step` simply never suggests compacting.

## Evals

`evals/` holds scenarios for `claude plugin eval`, each run with and without the plugin:

```text
claude plugin eval . --scaffold --allow-tools Bash Write Edit
```

Where the eval's sandbox leaves the agent without a working shell, as on some Linux machines, the `step` cases say nothing about the plugin; compare those with headless runs in a real project folder. Compaction is not covered there; it is checked by hand with `/compact` in real sessions.

## License

MIT
