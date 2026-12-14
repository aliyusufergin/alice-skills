---
name: delegate
user-invocable: false
description: Hands work to a subagent, or to another company's coding agent where the project allows it, and tells the user about each hand-off. Use before handing any work to a subagent, and before implementing a step where the project allows another agent.
---

Subagents keep this session light and give views free of its context. Where the project allows it, another company's coding agent installed here can take part of that work: its model misses different things than Claude does, and it runs on its own quota rather than the user's Claude quota. Speak to the user in their language throughout, including brief notes between tool calls.

## Every hand-off

When you report what the hand-offs found, give one line per agent, a Claude subagent or `claude -p` as much as another agent: which agent, model and effort it actually ran on, and what it was asked to do, so the user can see where their work and quota went. For example:

```text
Claude, claude -p (<model>, <effort>): checked the change against the spec
<other agent> (<model>, <effort>): the same check, read-only
```

## Whether another agent may be used

The project's code leaves the machine for that agent's company, so use one only where `.work/knowledge.md` records the user's yes and names the agents allowed. The plugin's README (`${CLAUDE_SKILL_DIR}/../../README.md`) names the agents these skills cover and has tested commands for them; read its "Other agents" section whole before looking for any, since agents it does not cover have no tested commands. If one of those is installed, the knowledge file records no answer, and the work has a record in `.work/`, ask once, before the first hand-off it could take part in so the answer can count for it: name the company that would receive the code, what the agent would do (checks, reading, and implementing steps by writing the project's files), and for each agent the one model you would use for checks, so the user can name another. Record the answer, the uses and the models agreed, nothing the user did not agree to and nothing about an agent they were not asked about, yes or no, so no later session asks again; if the knowledge file does not exist yet, create it as the record section of `step` (`${CLAUDE_SKILL_DIR}/../step/SKILL.md`) says, including its `CLAUDE.md` import; the user can change it at any time. A recorded yes is the user's go-ahead for the uses it names, by the agents it names, given in the knowledge that the code leaves the machine; a yes naming only checks covers only checks.

Use the README's commands, which carry the agents' traps: they run outside Claude Code's sandbox, so their own limits are the only guard, and some write files unless the command itself forbids it, which a request in the brief does not do. Run each call in the background with a time limit, write nothing yourself while it runs, and compare `git status -uall` and `git diff` before and after it, since these agents change their behaviour from release to release. These miss untracked and ignored files, so they are a backstop, not a guard. A change the command should have prevented means a guard failed: stop the agent, tell the user what changed, and build on nothing it wrote.

## Independent checks

Run each allowed agent that is installed beside the Claude checker the check already uses, not instead of it, even one that did other work in this step: each finds partly different faults. Give all the same brief and the read-only command, since a check that edits what it checks leaves this session working on files it has not seen; where `step` made a copy of the project for the check, run them in it, so they too see only the spec and the change. Choose from the models installed at that moment: the strongest, judged by the agent's own descriptions rather than list order (where it gives none, by the names, telling the user it is a guess rather than leaving the agent out), at high effort, since a weaker reviewer adds nothing measurable; a model the user named in the knowledge file wins.

## Work off Claude's quota

What enters this session is re-read on every later turn, so give another agent the work whose bulk would otherwise land here: investigation and heavy reading (a codebase, logs, long output), which return a short summary, with the read-only command; and implementing a step the spec already defines, with the write command, which lets the agent change the project's files but not `.work/` or `.git/`, and outside the project only temporary folders. Match the model and effort to the task's weight rather than taking the strongest; a model the user named wins. Leave that material to the agent while it works, since reading it yourself as well spends what the hand-off saves; afterwards check only the claims you will build on. Hand over implementation only when `git status` is clean, so that everything that changes is the agent's: its diff is then what the comparison above shows. Without git, with uncommitted changes, or when ignored files the work could damage (such as local data) have no copy, implement it yourself.

## Its result

Read the other agent's report as claims and keep only the findings that hold, since a reviewer can be confidently wrong; then treat them as the work that asked for them says. Read an implementation's diff whole and verify it as you would your own work before keeping any of it; undo what you do not keep with `git restore` on those paths and by deleting the new files it made, never with a command that also removes ignored files. An allowed agent that is missing, an empty result, an error or a timeout is a failure, not a clean report: stop the agent if it is still running, undo an implementation as above, do the work without it (a check on the Claude checker's alone) and tell the user.
