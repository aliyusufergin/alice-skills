---
name: delegate
user-invocable: false
description: Hands work to a subagent, or checks and reading to another
  company's coding agent where the project allows it, and tells the user about
  each hand-off. Use before handing any work to a subagent.
---

Subagents keep this session light and bring a perspective free of its context.
Where the project allows it, another company's locally installed coding agent
can also check work and read for you. Its blind spots differ from Claude's
and it uses its own quota.

## Every hand-off

When reporting findings, give one line per agent, including Claude
subagents. Show the assignment and actual agent, model and effort
so the user knows where the work and quota went.

```text
Claude, checker (<model>, <effort>): checked the change against the spec
<other agent> (<model>, <effort>): the same check, read-only
```

## Permission for another company's agent

Using another company's agent sends project code to that company.
Use it only with the user's informed approval in `.work/knowledge.md`.

A recorded yes is the user's go-ahead for exactly the agents and uses
it names. Permission for checks alone covers only checks.
Implementing stays with Claude, even where an older yes allows it.

If the work has a record in `.work/` and the knowledge file is missing
or says nothing about other companies' agents, load `start`
(`${CLAUDE_SKILL_DIR}/../start/SKILL.md`) before the first hand-off,
so the answer can apply to it.

## Running another company's agent

Use the commands in `${CLAUDE_SKILL_DIR}/references/agents.md`.
These agents run outside Claude Code's sandbox, so the command's own limits
are the only guard. A request in the brief cannot replace them.

Run each call in the background with a time limit.

## Independent checks

Run every installed, approved agent alongside the `checker` agent,
even one used earlier this step. Each catches different faults.

Give all the same brief. Tell the other agents to open nothing in `.work/`
but the spec, as `checker` already knows.

Use high effort. If the user named a model in the knowledge file, use it.
Otherwise choose the strongest model currently installed.
Rank models by the agent's descriptions, ignoring list order.
If descriptions are missing, use the names and tell the user you're guessing.

Write nothing yourself while a check runs, and compare `git status -uall`
and `git diff` before and after. `checker` has a shell and other agents'
limits change between releases. If the project changed, tell the user what
changed, and settle it before building on it.

## Heavy reading

This session rereads its context each turn. Hand off investigation and
reading that would otherwise bring large amounts of material into it,
such as codebases, logs and long output, and ask for a short summary.

Choose the model and effort based on how demanding the task is.
The user's model choice wins.

Leave the material to the agent while it works. Reading it twice
would waste the tokens you saved. Afterwards, check only the claims
you'll rely on.

## Results and failures

Reviewers can be confidently wrong. Keep only the findings that hold.

A missing approved agent, an empty result, an error or a timeout means
the call failed. Never count a failure as a clean report.
Stop the agent if it's still running, finish without it and tell the user.

Speak to the user in their language throughout, including brief notes
between tool calls.
