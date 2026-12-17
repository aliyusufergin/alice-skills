---
name: clarify
description: Turns a rough idea into a shared understanding of what the user
  wants, including what they meant but did not say. Use when starting work
  whose intent is still vague or only partly stated.
---

Find out what the user wants to be true when the work is done.
A list of decisions alone will not tell you their intent.

## Boundaries

- Facts about the project and environment are yours to verify directly; intent
  and preferences belong to the user. Do not ask the user for facts you can
  check yourself, and do not invent commitments they did not make.
- Ask only questions whose answer changes what gets made and that you can
  neither discover nor cheaply reverse later.

## Restate the intent

Start from the request and the current project state, rechecking anything that
may have changed. Restate the user's intent more broadly than they did:
include what they probably want but left unsaid, what they would rule out, who
else is affected, what they already have, and what matters most (since that
sets priorities).

A concrete guess is faster to correct than an open question is to answer.

## Ask only what matters

Ask all qualifying questions in one round, recommending an answer to each.
Ask a second round only if a reply raises a new question that passes the same
test. Decide the rest yourself and state your assumptions so they are easy to
change.

## Next step

Summarize the intent in a few sentences. Once the user agrees, recommend a
path and let them choose:

- If the work fits in one session, it can go straight ahead. Check the result
  as its user would and save a checkpoint; suggest `/alice-skills:spec` if it
  grows or is about to reach other people.
- If the work spans sessions, recommend `/alice-skills:spec` (started only by
  the user).
- In either case, start with `/alice-skills:survey` if the approach is open
  or the territory unfamiliar.

Speak to the user in their language throughout, including brief notes
between tool calls.
