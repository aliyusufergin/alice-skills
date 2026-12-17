---
name: spec
disable-model-invocation: true
description: Writes the smallest spec that lets a fresh agent do the intended
  work safely. Use only when the user invokes it for clarified work that spans
  more than one session and has no spec yet.
---

Capture what must stay true and what done means. Leave the approach to the
agents doing the work, who will know more by then.

## Boundaries

- Do not start implementing the work from this skill; stop once the spec is
  saved, checked, and shown to the user for approval.
- Keep commitments few — make one only when the user insists or a mistake
  would be costly to undo. Other decisions belong under Assumptions so later
  work can overturn them with evidence.
- Cut a line if removing it would neither mislead a fresh agent nor drop
  something the user cares about.
- Write the record in English.

## Before writing

Use the conversation, any `survey.md`, and `.work/knowledge.md`. Settle open
decisions, asking only questions that pass the test in `clarify`
([clarify](../clarify/SKILL.md)).

If a commitment depends on a judgement word like "certain" or "safe", state
what it covers. Describe outcomes; name internal parts only when something
outside the work depends on them.

## Spec template

Keep these exact headings so Claude Code, Codex, and Antigravity sessions
read the same spec:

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
```

## Check the spec

Load `delegate` before the hand-off. Give a fresh subagent the spec first,
followed at the end by the check request: find contradictions and places
where two agents could produce results the user would see as different.
The subagent usually inherits project instructions, as the agents doing the
work will.

Resolve confirmed gaps briefly. Ask the user about decisions they own, and
leave differences they would not care about open.

## The record

Save the spec at `.work/<name>/spec.md`. Write the first `next.md` beside it
in `step`'s handover format ([step](../step/SKILL.md), `## Facts` and
`## Proposal`), proposing the first goal under `## Proposal`. Until the user
approves the spec, state under `## Facts` that the spec awaits their approval
so a later session asks before starting.

Show the spec to the user. Once they approve it, remove that awaiting-approval
line from `next.md` and point them to `/alice-skills:step`.

Speak to the user in their language throughout, including brief notes
between tool calls.
