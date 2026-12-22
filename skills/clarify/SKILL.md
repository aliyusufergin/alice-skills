---
name: clarify
description: Turns a rough idea into a shared understanding of what the user
  wants, including what they meant but did not say, and says what comes next.
  Use when starting something whose intent is still vague or only partly
  stated, or when the user asks how to begin or what the next step is.
---

Find out what the user wants to be true when the work is done.
A list of decisions alone won't tell you their intent.

If the work already has a spec in `.work/`, `/step` continues it.
If the intent is already clear, go straight to "Next step".

## Restate the intent

Start with the request and project. Recheck anything that may have changed.
Facts are yours to find. Intent and preferences belong to the user.

Restate the user's intent more broadly than they did. Include what they
probably want but left unsaid, what they'd rule out, who else is affected
and what they already have.

A concrete guess is faster to correct than an open question is to answer.
Say what you think matters most, since that sets priorities.

## Ask only what matters

Ask only if the answer changes what gets made and you can neither
discover it nor cheaply reverse the decision later.

Ask all qualifying questions in one round. Recommend an answer to each.
Ask again only if a reply raises a new question that passes the same test.

Decide the rest and state your assumptions so they're easy to change.

## Next step

Summarize the intent in a few sentences. Once the user agrees,
recommend a path and let them choose.

- If the work fits in one session, it can go straight ahead.
  Check it as its user would and save a checkpoint. Suggest `/spec`
  if it grows or is about to reach other people.
- If the work spans sessions, recommend `/spec`. It writes down what they
  want and how they'll know it's done, so they won't have to explain it
  again. Only the user can start it, so say that and give the command
  as this session lists it, for example `/alice-skills:spec`.

In either case, start with `/survey` if the approach is open or
the territory unfamiliar.

Speak to the user in their language throughout, including brief notes
between tool calls.
