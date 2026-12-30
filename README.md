# alice-skills

[Install for Claude Code](#claude-code) · [Install for Claude Projects](#claude-projects) · [Install for Codex](#codex) · [Install for Antigravity](#antigravity)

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

Work that spans sessions keeps its record in `.work/<name>/`. When it begins, `start` sets up the project in one round: `.work/knowledge.md`, imported by the project's `CLAUDE.md` (or its `AGENTS.md`, if that is the file it uses) so every session loads it; whether the repository is public, since `.work/` holds facts about you (this plugin's repository keeps it ignored, with a repository of its own); a local Git repository, offered if the project has none; and other companies' agents installed here (see below). The skills then commit the work and its record together at each checkpoint (the record only in its own repository when the project ignores `.work/`), keep the knowledge file short (past 400 words, it keeps a one-line pointer to detail only some work needs and moves that detail to its own file in `.work/`), and list in `.work/setup.md` whatever the work installs or changes outside the project, with how to undo it.

Plans are rewritten as the work teaches something. The user owns intent, commitments, "not doing" and "done means". Agents own the route.

Before adding a line to a skill, ask whether the model would go wrong without it.

## Install

### Claude Code

Run these commands in Claude Code.

```text
/plugin marketplace add aliyusufergin/alice-skills
/plugin install alice-skills@alice-skills
```

### Claude Projects

Threads that Claude starts in the cloud load the plugins of your claude.ai account, not the ones installed on your computer. This version is on the `claude-projects` branch, and the documented ways to add a marketplace on claude.ai take a repository but no branch, so add it as a file:

1. Download the branch as a zip: on GitHub, choose the `claude-projects` branch, then **Code > Download ZIP**.
2. On [claude.ai/customize/plugins](https://claude.ai/customize/plugins), turn off or remove the `alice-skills` you already have. Both have the same name, and with two enabled it is not documented which one loads.
3. Choose **Add > Upload plugin** and pick the zip.
4. Start a new thread. Running threads keep the plugin they started with.

An uploaded plugin does not follow the repository: for a newer version, upload it again. To go back, remove it and turn the other one on. Your account's plugins also reach Claude Code on computers where you are signed in, unless one of the same name is installed there; outside a project this version works in `.work/` as before.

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

## In a Claude project

Each cloud thread of a [project](https://code.claude.com/docs/en/claude-projects) starts from a fresh clone of its repositories, so a record kept there is lost if Git ignores it and stays on an unmerged branch if it doesn't. Where `/mnt/project-files/` exists, the skills therefore keep the record in `/mnt/project-files/work/`, which all the project's cloud threads share. What else changes is in [`projects.md`](skills/step/references/projects.md); outside a project the record works as before.

- **Starting:** put `/alice-skills:spec` at the start of a message in a thread. After other text it did not run when tried.
- **Memory:** the project's memory holds one line that points to the record. `knowledge.md` stays the only place for what the skills look up.
- **One thread per work:** a thread marks the work as held in `next.md`, and another one leaves the work alone and asks you, unless that thread has stopped. This is an instruction, not a lock: the folder keeps the last write and shows it with a delay, so two threads can in rare cases still collide.
- **Backups:** each time a thread takes a work, it copies the record to `work/history/`. Nothing removes those copies, so delete old ones when you like.
- **Going on elsewhere:** a thread on your own computer (Remote Control) uses the plugin installed there and does not see the folder, and neither does a plain Claude Code session, so continue the work in the project's cloud threads.
- **Compaction:** the hook looks in the shared folder first. In a project's thread it was seen to load, not yet to run at a real compaction.

## Hooks

The plugin runs a small shell script (`hooks/compact.sh`) around each compaction. When the project has work in progress in its record (a `next.md` handover), it asks the summary to keep what exists only in the conversation rather than what the record already holds, and reminds the agent to re-read the record afterwards; otherwise it prints nothing. It also prints nothing when a subagent compacts, so a subagent given only part of the work (such as an independent check) is not sent to read the whole record. That silence needs Claude Code 2.1.323 or later, the first version whose compaction hooks receive the subagent's `agent_id`; before it, a compacting subagent is also told to re-read the record. It needs `sh`, so on Windows it works only with Git Bash or WSL.

## Independent checks

The plugin's own `checker` agent looks at a spec before it is shown to you, and at the work when much will rest on a step, at milestones, before anything hard to undo and at the end. It starts without your `CLAUDE.md` or `AGENTS.md` and the knowledge file (`omitClaudeMd`), since what they say could fill a gap in the spec and hide it. It gets the spec, the changes, what you were told and how to run the work, and it can run the tests and reproduce a fault. In a Claude project it still sees the project's memory, which is one more reason to keep only a pointer there.

It works on a temporary copy of a commit, so Claude can carry on meanwhile. It has a shell, so its instructions, not a barrier, keep it to that copy and out of the rest of `.work/`. It needs Claude Code 2.1.271 or later; before that it also sees the knowledge file, as does the ordinary subagent Claude falls back to, and tells you about, when `checker` fails.

## Other agents

If Codex CLI (OpenAI) or Antigravity CLI (Google) is installed, Claude can also have it check the work at milestones, before anything hard to undo or that reaches others, and at the end, since a different model misses different things, and do heavy reading that would use your Claude quota. This sends the project's code to that company. `start` asks you about each agent and records your answer in `.work/knowledge.md`; without a yes, none is used. They only read: Claude does the implementing. They start outside the project, so its instruction files and the knowledge file don't load by themselves. Antigravity cannot run anything. The commands, their limits and the versions they were tested with are in [`agents.md`](skills/delegate/references/agents.md).

## Evals

`evals/` holds scenarios for `claude plugin eval`, each run with and without the plugin:

```text
claude plugin eval . --scaffold --allow-tools Bash Write Edit
```

Where the eval's sandbox leaves the agent without a working shell, as on some Linux machines, the `step` cases say nothing about the plugin; compare those with headless runs in a real project folder. Compaction is not covered there; it is checked by hand with `/compact` in real sessions.

## License

MIT
