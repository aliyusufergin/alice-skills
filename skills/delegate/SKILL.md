---
name: delegate
user-invocable: false
description: Hands work to a subagent, or to another company's coding agent
  where the project allows it, and tells the user about each hand-off. Use
  before handing any work to a subagent, and before implementing a step where
  the project allows another agent.
---

Subagents keep this session light and bring a perspective free of its context.
Where the project allows it, another company's locally installed coding agent
can help. Its blind spots differ from Antigravity's and it uses its own quota.

## Every hand-off

When reporting findings, give one line per agent, including Antigravity
subagents and `agy -p`. Show the assignment and actual agent, model
and effort so the user knows where the work and quota went.

```text
Antigravity, agy -p (<model>, <effort>): checked the change against the spec
<other agent> (<model>, <effort>): the same check, read-only
```

## Permission for another company's agent

Using another company's agent sends project code to that company.
Use it only with the user's informed approval in `.work/knowledge.md`.

A recorded yes is the user's go-ahead for exactly the agents and uses
it names.
Permission for checks alone covers only checks.

### When to ask

Before looking for agents, read all of "Other agents" in the plugin README
([README](../../README.md)). Only agents it covers have tested commands.

Ask once if a covered agent is installed, the work has a record in `.work/`
and the knowledge file has no answer. Ask before the first hand-off the
agent could join so the answer can apply to it.

- Name the company that would receive the code.
- Explain what the agent would do, including checks, reading and
  (where its write command is covered) implementing steps by writing
  project files.
- Propose one model per agent for checks so the user can choose another.

### What to record

Record the answer, yes or no, so later sessions needn't ask again.
Write the record in English.
Include only agents you asked about and the uses and models agreed on.
The user can change their answer anytime.

If the knowledge file is missing, follow "The record" in `step`
([step](../step/SKILL.md)) to create it and add its `AGENTS.md` import.

## Running external agents

Use the README commands. These agents run outside Antigravity's terminal
sandbox with only their own limits. Some write unless the command forbids it.
A request in the brief cannot enforce that.

Run each call in the background with a time limit.
Write nothing yourself while it runs.

Behaviour varies by release, so compare `git status -uall` and `git diff`
before and after each call. These checks can miss changes to untracked
or ignored files. They cannot prevent writes.
`step`'s copy has no Git. There, list the files changed, added or removed
after the brief was written, using the README commands.

A change the command should have prevented means a guard failed.
Stop the agent, tell the user what changed and build on nothing it wrote.

## Independent checks

Run every installed, approved agent alongside the usual Antigravity checker,
even one used earlier this step. Each catches different faults.

Give all the same brief and use read-only commands. Edits during review
would leave this session working on unseen changes. If `step` made a copy,
run them there so they see only what the Antigravity checker sees.

Use high effort. If the user named a model in the knowledge file, use it.
Otherwise choose the strongest model currently installed, since weaker
reviewers add no measurable value.

Rank models by the agent's descriptions, ignoring list order.
If descriptions are missing, use the names and tell the user you're
guessing. Keep the agent in the check.

## Work off Antigravity's quota

This session rereads its context each turn. Hand off work that would
otherwise bring large amounts of material into the session.

- For investigation and heavy reading (codebases, logs, long output),
  use the read-only command and ask for a short summary.
- For implementation of a step the spec already defines, by an agent
  whose write command the README covers, use the write command. It allows
  changes to project files except `.work/` and `.git/`. Outside the
  project it allows writes only in temporary folders.

Choose the model and effort based on how demanding the task is.
Don't default to the strongest model. The user's model choice wins.

Leave the material to the agent while it works. Reading it twice
would waste the tokens you saved. Afterwards, check only the claims
you'll rely on.

### When to implement it yourself

Hand off implementation only with a clean `git status` so the entire diff
belongs to the agent. Implement the step yourself in any of these cases.

- Git is unavailable or the project doesn't use it.
- There are uncommitted changes.
- Ignored files the work could damage, such as local data, have no backup.

## Results and failures

Keep only the reported findings that hold. Reviewers can be confidently
wrong.
Handle confirmed findings as the requesting work directs.

Read the full implementation diff and verify it as your own work
before keeping any of it.

Before undoing rejected edits, save their diff, binary changes included,
and any new files to a temporary folder, and tell the user where.
The user may have edited the same files meanwhile.
Then undo them with `git restore` on those paths and delete the new files.
Never use a command that also removes ignored files.

A missing approved agent, an empty result, an error or a timeout means
the call failed. Never count a failure as a clean report.

Stop the agent if it's still running and undo its implementation as above.
Finish without it and tell the user.
For a failed check, rely on the Antigravity checker alone.

Speak to the user in their language throughout, including brief notes
between tool calls.
