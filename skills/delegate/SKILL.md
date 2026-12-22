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

## While an agent with a shell runs

This covers any reviewer and every other company's agent, for checks and
reading alike. Their limits can fail or change between releases.

Write nothing yourself while it runs. Before and after, compare
`git status -uall`, `git diff HEAD` and checksums of the untracked files,
which Git lists only by name. This misses changes to ignored files.
Without Git, compare checksums of the project's files.

If the project changed, find out who changed it, since the user may have
been editing. Leave the user's edits alone. If it was the agent, stop it,
tell the user and build on nothing it wrote. Before undoing its changes,
save them, new and binary files included, to a temporary folder and say where.
Undo only those paths, never with a command that also removes ignored files.

## Independent checks

Run every installed, approved agent alongside the `checker` agent,
even one used earlier this step. Each catches different faults.

If `checker` isn't available or fails twice, use another subagent. Give it
the limits in `${CLAUDE_SKILL_DIR}/../../agents/checker.md` and tell the user
it also saw the knowledge file.

Give all the same questions and facts. Tell the other agents also to open
nothing in `.work/` but the spec, as `checker` already knows.

Use high effort. `checker` runs on this session's model. For another
company's agent, use the model the user named in the knowledge file,
or else the strongest one currently installed.
Rank models by the agent's descriptions, ignoring list order.
If descriptions are missing, use the names and tell the user you're guessing.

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
Stop the agent if it's still running and tell the user. Finish without
another company's agent, but not without the Claude check.

Speak to the user in their language throughout, including brief notes
between tool calls.
