---
name: delegate
user-invocable: false
description: Hands work to a subagent, or also to another company's coding agent where the project allows it, and tells the user about each hand-off. Use before handing any work to a subagent.
---

Subagents keep this session light and give views free of its context. Where the project allows it, another company's coding agent installed here can join that work: its model misses different things than Claude does, and it runs on its own quota rather than the user's Claude quota. Speak to the user in their language.

## Every hand-off

When you report what the hand-offs found, give one line per agent, a Claude subagent as much as another agent: which agent, model and effort, and what it was asked to do, so the user can see where their work and quota went. A Claude subagent runs on this session's model and effort unless you set others. For example:

```text
Claude subagent (<model>, <effort>): checked the change against the spec
<other agent> (<model>, <effort>): the same check, read-only
```

## Whether another agent may be used

The project's code leaves the machine for that agent's company, so use one only where `.work/knowledge.md` records the user's yes and names the agents allowed. The plugin's README (`${CLAUDE_SKILL_DIR}/../../README.md`) names the agents these skills cover and has tested commands for them; read its "Other agents" section whole before looking for any, since agents it does not cover have no tested commands. If one of those is installed and the knowledge file records no answer, ask once, before the first independent check runs so the answer can count for it, naming the company that would receive the code and, for each agent, the one model you would use for checks, so the user can name another; record the answer and the models agreed, nothing the user did not agree to, yes or no, so no later session asks again. When the user gives or changes it at any other time, record that too. A recorded yes is the user's go-ahead for these hand-offs to the agents it names, given in the knowledge that the code leaves the machine; it covers no other agent.

## Independent checks

Run the other agent beside the Claude subagent the check already uses, not instead of it: the two find partly different faults. Give both the same brief. The other agent may change no file, since a check that edits what it checks leaves this session working on files it has not seen.

Use the README's commands, which carry the agents' traps: they run outside Claude Code's sandbox, so their own limits are the only guard, and some write files unless the command itself forbids it, which a request in the brief does not do. Choose from the models installed at that moment: the strongest, judged by the agent's own descriptions rather than list order (where it gives none, by the names, telling the user it is a guess rather than leaving the agent out), at high effort, since a weaker reviewer from another company adds nothing measurable; a model the user named in the knowledge file wins. Run the call in the background with a time limit, and compare `git status` before and after it: these agents change their behaviour from release to release, and a change there means a guard failed, so tell the user and build on nothing the agent wrote.

## Its result

Read the other agent's report as claims and keep only the findings that hold, since a reviewer can be confidently wrong; then treat them as the check that asked for them says. An empty result, an error or a timeout is a failure, not a clean report: go on with the Claude subagent's check alone and tell the user.
