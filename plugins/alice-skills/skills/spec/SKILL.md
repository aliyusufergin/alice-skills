---
name: spec
description: Writes the smallest spec that lets a fresh agent do the intended
  work safely. Use when clarified work will span more than one session and has
  no spec yet. Start only when the user explicitly invokes this skill.
---

Only start on explicit invocation. If a spec already exists, preserve it
and suggest step or steer as appropriate.

Capture what must stay true and what done means. Leave the approach
to the agents doing the work, who will know more by then.

## Before writing

Use the conversation, any `survey.md` and `.work/knowledge.md`.
Reuse the survey's work directory when present.
Settle open decisions. Ask only questions that pass the test in
`clarify` (`../clarify/SKILL.md`).

Keep commitments few. Make a commitment only when the user insists
or a mistake would be costly to undo. Other decisions are assumptions
that later work may overturn.

If a commitment depends on a word like "certain" or "safe", show
the user what you understand it to cover.

Describe outcomes. Name parts of the work only when something outside
it depends on them. Leave other details to the agents doing the work.

Cut a line if removing it would neither mislead a fresh agent
nor cost the user something they care about.

## Spec template

```markdown
# <Name of the work>

## Intent
Outcome, audience, purpose and scale, close to how the user put it.

## Commitments
What must stay true. Changes require user approval.

## Not doing

## Done means
List a few checks the user would make. Go beyond checking what the work
produced and verify that it serves its purpose.

For each check, say how to perform it and what to observe, not judge.
Use the method in the knowledge file when it gives one.

## Assumptions
Guesses an agent might get wrong without noticing. Revise with evidence.

## Route
A broad outline of remaining work in rough order, with unknowns explicit.
Mark the few points the user would want to review with MILESTONE.
Move finished items to `done.md` and findings to the journal or knowledge file.
```

## Check the spec

Read [delegate](../delegate/SKILL.md) first. Give a fresh, authorized
Codex subagent only the draft spec. Ask it to look for contradictions
and for places where two agents
could produce results the user would see as different. It may also load
the project's instructions, as the agents doing the work will.
If delegation is unavailable, review the draft yourself and disclose that
the check was not independent.

Resolve those gaps briefly. Ask the user about decisions they own.
Leave differences they wouldn't care about open.

## The record

Write the record in English. Save the spec at `.work/<name>/spec.md`.
Use [step](../step/SKILL.md) for the record conventions and write the
first `next.md` beside the spec in its handover format.
Propose the first goal there. Until the user approves the spec, say under
Facts that it awaits their approval, so a later session asks before starting.

Show the spec to the user. Once they approve it, remove that line from
`next.md` and point them to `$alice-skills:step`.

Speak to the user in their language throughout, including brief notes
between tool calls.
