---
name: spec
disable-model-invocation: true
description: Writes the smallest spec that lets a fresh agent do the intended
  work safely. Use when clarified work will span more than one session and has
  no spec yet.
---

Capture what must stay true and what done means. Leave the approach
to the agents doing the work, who will know more by then.

## Before writing

Use the conversation, any `survey.md` and `.work/knowledge.md`.
Settle open decisions. Ask only questions that pass the test in
`clarify` (`${CLAUDE_SKILL_DIR}/../clarify/SKILL.md`).

Keep commitments few. Make one only if the user insists or a mistake would
be costly to undo. Treat other decisions as assumptions the work may
overturn. If a commitment hinges on words like "certain" or "safe", explain
to the user what you take them to cover.

Describe outcomes. Name parts only when something outside the work
depends on them. Leave other details to the agents. Cut any line whose
absence would neither mislead a fresh agent nor cost the user something
they care about.

## Spec template

```markdown
# <Name of the work>

## Intent
Outcome, audience, purpose and scale in the user's words.

## Commitments
What must stay true. Changes require user approval.

## Not doing

## Done means
A few things the user would check to see if the work serves its purpose,
not only what it produced.
Give each an observable test. Use the knowledge file's method when given.

## Assumptions
Guesses an agent might get wrong without noticing. Revise with evidence.

## Route
A broad outline of remaining work in rough order, with unknowns explicit.
Mark the few points the user would want to review with MILESTONE.
Move finished items to `done.md` and findings to the journal or knowledge file.
```

## Check the spec

Load `delegate` before handing only the spec to a fresh subagent.
Ask it to find contradictions and places where two agents might produce
results the user would see as different.

Resolve those gaps briefly. Ask the user about decisions they own.
Leave differences they wouldn't care about open.

## The record

Write the record in English. Save `.work/<name>/spec.md` beside the other
records. Write the first `next.md` in the `/step` handover format,
proposing the first goal. Show the spec to the user.
Once they approve it, point them to `/step`.

Speak to the user in their language throughout, including brief notes
between tool calls.
