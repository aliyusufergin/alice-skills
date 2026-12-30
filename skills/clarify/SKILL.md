---
name: clarify
description: Turns a rough idea into a shared understanding of what the user
  wants, including what they meant but did not say, and says what comes next.
  Use when starting something whose intent is still vague or only partly
  stated, or when the user asks how to begin or what the next step is.
---

Find out what the user wants to be true when the work is done.

If the work already has a spec in `.work/` (`/mnt/project-files/work/` in a
Claude project), `/step` continues it.
If the intent is already clear, go straight to "Next step".

## Restate the intent

Look up what you can. Intent and preferences are the user's to give.

Say the intent back more broadly than they put it: what they probably want
but left unsaid, what they'd rule out, who else is affected, what they already
have, and what you think matters most. A concrete guess is faster to correct
than an open question is to answer.

## Ask only what matters

Ask only if the answer changes what gets made and you can neither discover it
nor cheaply reverse the decision later. Decide the rest and state your
assumptions.

Ask in one round, with a recommended answer to each. Hold back a question that
depends on another's answer. Ask again only for those, or if a reply raises
a new question that passes the same test.

## Next step

Once the user agrees with the intent, recommend a path and let them choose.

- Work that fits in one session can go straight ahead. Suggest `/spec` if it
  grows or is about to reach other people.
- For work that spans sessions, recommend `/spec`. It writes down what they
  want and how they'll know it's done, so they won't have to explain it again.
  Only the user can start it, so give the command as this session lists it,
  for example `/alice-skills:spec`, to send as a message of its own: after other
  text it does not run.

In either case, start with `/survey` if the approach is open or
the territory unfamiliar.
