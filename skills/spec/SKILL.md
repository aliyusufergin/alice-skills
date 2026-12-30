---
name: spec
disable-model-invocation: true
description: Writes the smallest spec that lets a fresh agent do the intended
  work safely. Use when clarified work will span more than one session and has
  no spec yet.
---

Capture what the user wants, why, and how they will know it is done.
The agents doing the work will know more by then, so leave the approach to
them, and room for better ideas than today's.

Load the `alice-skills:start` skill first.

In a Claude project (`/mnt/project-files/` exists), first read
`${CLAUDE_SKILL_DIR}/../step/references/projects.md`: `.work/` is
`/mnt/project-files/work/` there.

Work from the conversation, any `survey.md` and `.work/knowledge.md`.
Ask only what passes the test under "Ask only what matters" in `clarify`
(`${CLAUDE_SKILL_DIR}/../clarify/SKILL.md`).

## The spec

Write it in English at `.work/<name>/spec.md`. Cut a line if removing it would
neither mislead a fresh agent nor cost the user something they care about.

```markdown
# <Name of the work>

## Intent
Outcome, audience, purpose and scale, close to how the user put it.
This leads: where an assumption or the route gets in its way, follow it.

## Commitments
What the user insists on, or what would be costly to undo. Few. Say what
is wanted and why rather than what is forbidden, so an agent can judge
the cases the line doesn't name. Changes require the user's approval.

## Not doing
What the user wants later, apart from what they don't want at all.

## Done means
A few checks the user would make that show the intent was met, each with
how to do it and what to observe.

## Assumptions
Guesses an agent might get wrong without noticing. Revise with evidence.

## Route
Remaining work in rough order, with unknowns explicit.
Mark the few points the user would want to review with MILESTONE.
```

A design idea is an assumption unless the user insists on it.
If a commitment depends on a word like "certain" or "safe", say what it covers.

Write the first `next.md` beside it, in the `/step` handover format, proposing
the first goal. Say under Facts that the spec awaits its check and the user's
approval, so a later session asks before starting.

## Check and approval

Load the `alice-skills:delegate` skill, then have the `checker` agent read
the spec, given only its path. Ask for contradictions, for places where two
agents could produce results the user would see as different, and for lines
that tie an agent's hands without serving the intent. Resolve what matters
and ask the user about decisions they own.

Show the user the whole spec in their language, since they approve every line
of it. Where a commitment adds much work or complexity, say what it costs and
what would happen without it. Once they approve, remove the line about
awaiting approval from `next.md` and point them to `/step`.
