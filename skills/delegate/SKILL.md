---
name: delegate
disable-slash-command: true
description: Hands work to a subagent, or to another company's coding agent
  where the project allows it, and tells the user about each hand-off. Use
  before handing any work to a subagent, and before implementing a step where
  the project allows another agent.
---

Subagents keep this session light and bring a fresh perspective. Where a
project allows it, another company's locally installed coding agent adds
independent blind spots and uses its own quota.

## Pre-action gates

1. **Consent before the first hand-off:** Using another company's agent sends
   project code to that company. Use it only with informed approval recorded
   in `.work/knowledge.md`. Only agents in [agents.md](references/agents.md)
   (`codex`, `claude`) have tested commands — ask about no others. Before the
   first hand-off a covered agent could join (including `spec` or `survey`
   subagents), check `command -v codex claude` and `.work/knowledge.md`: if a
   covered agent is installed, the work has a `.work/` record, and
   `knowledge.md` has no answer, stop and ask once before proceeding:
   - Name the company that would receive the code.
   - Explain the covered uses: checks, reading, and (where a write command is
     covered) implementing steps by writing project files.
   - Propose one model per agent for checks so the user can choose another.
2. **Scope of consent:** A recorded yes covers only the agents, uses, and
   models it names. Permission for checks alone never permits reading or
   implementation.
3. **Never weaken or improvise guards:** Run only the tested commands in
   [agents.md](references/agents.md). If a newer CLI rejects a required
   restriction flag or a guard fails, stop and tell the user rather than
   improvising a weaker command.
4. **Report every hand-off:** When reporting findings, give one line per
   agent (including Antigravity subagents and `agy -p`) showing assignment,
   actual agent, model, and effort:

```text
Antigravity, agy -p (<model>, <effort>): checked the change against the spec
<other agent> (<model>, <effort>): the same check, read-only
```

## Record the answer

Write the user's yes or no in English in `.work/knowledge.md` so later
sessions do not ask again. Include only the agents you asked about and the
uses and models agreed on; the user can change their answer anytime.

If `.work/knowledge.md` is missing, follow "Project knowledge" in `step`
([step](../step/SKILL.md)) to create it and attach the rule-file import.

## Running external agents

Use the commands and limits in [agents.md](references/agents.md). External
agents run outside Antigravity's terminal sandbox with only their own flags
as guards; a prompt instruction cannot enforce read-only behaviour.

- Run each call in the background with a time limit. Write nothing yourself
  while it runs.
- Verify guards after every call as [agents.md](references/agents.md)
  describes (`git diff --no-index --binary` against the untouched baseline in
  a review snapshot; `git status -uall` and `git diff` before/after in Git
  projects; file listing and timestamps in non-Git directories).
- A change the command should have prevented means a guard failed: stop the
  agent, tell the user what changed, and build on nothing it wrote.

## Independent checks

Run every installed, approved external agent alongside Antigravity (`agy -p`)
in the same review snapshot with the same data-first brief, read-only, even
if an agent was used earlier in the step.

Use high effort. Use the model recorded in `.work/knowledge.md`; otherwise
choose the strongest installed model ranked by the agent's descriptions
(ignoring list order). If descriptions are missing, choose from the names,
tell the user you are guessing, and keep the agent in the check.

## Work off Antigravity's quota

This session rereads its context each turn. Hand off work that would pull
large material into the session:

- **Investigation and heavy reading:** use the read-only command and ask for
  a concise summary.
- **Implementation of a spec-defined step:** where a write command is covered
  in [agents.md](references/agents.md), use it (project files excluding
  `.work/` and `.git/`; temporary folders remain writable for builds/tests).

Match model and effort to task demand instead of defaulting to the strongest
model; the user's recorded model choice wins. Leave the material to the agent
while it runs, and afterward verify only the claims you rely on.

### When to implement it yourself

Hand off implementation only with a clean `git status` so the entire diff
belongs to the agent. Implement the step yourself if Git is unavailable,
uncommitted changes exist, or ignored files (such as local data) have no
backup and could be damaged.

## Results and failures

- Keep only confirmed findings — reviewers can be confidently wrong. Handle
  confirmed findings as the requesting skill directs.
- Read the full implementation diff and verify it as your own work before
  keeping any of it.
- Before undoing rejected edits, save their diff (including binaries) and any
  new files to a temporary folder and tell the user where, since the user may
  have edited the same files meanwhile. Then undo with `git restore` on those
  paths and delete the new files. Never run a command that also removes
  ignored files.
- A missing approved agent, empty output, error, or timeout counts as a failed
  call, never a clean report. Stop the agent if still running, undo partial
  edits as above, finish without it, and tell the user. For a failed external
  check, rely on the Antigravity checker alone.

Speak to the user in their language throughout, including brief notes
between tool calls.
