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
| `spec` | Write the smallest spec a fresh agent can work from safely |
| `step` | Continue the work in verified steps, keeping the next one ready |
| `steer` | Fold a new idea or change of mind into work underway |
| `ask-alice` | Map of the flow and how to explain it to the user |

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

The plugin runs a small shell script (`hooks/compact.sh`) around each compaction. When the project has work in `.work/`, it asks the summary to keep what exists only in the conversation rather than what the record already holds, and reminds the agent to re-read the record afterwards; otherwise it prints nothing. It also prints nothing when a subagent compacts, so a subagent given only part of the work (such as an independent check) is not sent to read the whole record. It needs `sh`, so on Windows it works only with Git Bash or WSL.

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
