---
name: delegate
user-invocable: false
description: Hands work to a subagent, or to another company's coding agent
  where the project allows it, and tells the user about each hand-off. Use
  before handing any work to a subagent, and before implementing a step where
  the project allows another agent.
---

Subagents keep this session light and give views free of its context.
Where allowed, another company's locally installed coding agent can help.
Its blind spots differ from Claude's and it uses its own quota.

## Every hand-off

When reporting findings, give one line per agent, including Claude
subagents and `claude -p`. Show the assignment and actual agent, model
and effort so the user knows where the work and quota went.

```text
Claude, claude -p (<model>, <effort>): checked the change against the spec
<other agent> (<model>, <effort>): the same check, read-only
```

## Permission for another company's agent

Project code leaves the machine for that company. Proceed only if
`.work/knowledge.md` records the user's informed approval for that
agent and that use.
A recorded yes counts as approval for the agents and uses it names.
Approval for checks alone covers only checks.

Before looking for agents, read all of "Other agents" in the plugin README
(`${CLAUDE_SKILL_DIR}/../../README.md`). Only agents it covers have
tested commands.

If a covered agent is installed, the work has a record in `.work/`
and the knowledge file records no answer, ask once before the first
eligible hand-off so the answer applies to it. Cover all three points.

- Name the company that would receive the code.
- Explain checks, reading and implementing steps by writing project files.
- Propose one model per agent for checks so the user can choose another.

Record the answer, yes or no, so later sessions needn't ask again.
Include only agents you asked about and the uses and models agreed on.
The user can change their answer anytime.

If the knowledge file is missing, create it and its `CLAUDE.md` import as
"The record" in `step` (`${CLAUDE_SKILL_DIR}/../step/SKILL.md`) describes.

## Running external agents

Use the README commands. These agents run outside Claude Code's sandbox
with only their own limits. Some write unless the command forbids it.
A request in the brief cannot enforce that.

Run each call in the background with a time limit. Write nothing yourself
while it runs. Behaviour varies by release, so compare `git status -uall`
and `git diff` before and after. These checks can miss changes to
untracked or ignored files. They cannot prevent writes.

If the command should have prevented a change, stop the agent,
tell the user what changed and build on nothing it wrote.

## Independent checks

Run every installed, approved agent alongside the usual Claude checker,
even one used earlier this step. Each catches different faults.

Give all the same brief and use read-only commands. Edits during review
would leave this session working on unseen changes. If `step` made a copy,
run them there so they too see only the spec and change.

Use high effort. Choose the strongest installed model unless the user
named another in the knowledge file. Weaker reviewers add no measurable
value. Rank models by the agent's descriptions, ignoring list order.
Without descriptions, infer from names and disclose the guess to the user
instead of skipping the agent.

## Work off Claude's quota

This session rereads its context each turn. Offload bulky work.

- Investigation and heavy reading (codebases, logs, long output)
  use the read-only command and return a short summary.
- Implementation of a step already defined by the spec uses the write
  command. Allow changes to project files except `.work/` and `.git/`.
  Outside the project allow only temporary folders.

Match model and effort to the task's weight. The strongest isn't needed.
The user's model choice wins.
Leave the material to the agent to avoid paying twice for reading it.
Afterwards verify only claims you'll rely on.

Hand off implementation only with clean `git status` so the entire diff
belongs to the agent. Implement it yourself without git, with uncommitted
changes or if ignored files at risk (such as local data) lack backups.

## Results and failures

Verify reported claims. Reviewers can be confidently wrong.
Handle confirmed findings as the requesting work directs.

Read the full implementation diff and verify it as your own before keeping
anything. Undo rejected edits with `git restore` on those paths and delete
new files the agent made that you reject. Never use a command that also
removes ignored files.

A missing approved agent, empty result, error or timeout means failure.
Never treat it as a clean report.
Stop the agent if still running, undo its implementation as above,
finish without it (for checks, rely on the Claude checker alone)
and tell the user.

Speak to the user in their language throughout, including brief notes
between tool calls.
