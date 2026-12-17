---
name: ask-alice
description: Explains which alice-skill comes next, where the work's record
  lives and how to put the flow to the user. Use when asked how Alice works or what
  comes next for a multi-session project.
---

These skills take a rough idea to completion across as many sessions as needed.
All are optional. Small, clear tasks need none.

## Which skill comes next?

- `$alice-skills:clarify`  The intent is vague or partly stated.
- `$alice-skills:survey`   The approach is open or the territory unfamiliar.
- `$alice-skills:spec`     Agreed work spans sessions with no spec. Only the user starts it.
- `$alice-skills:step`     Work continues from a spec.
- `$alice-skills:steer`    The user changes the goal, scope or plan mid-work.

Usually clarify, survey if needed, write a spec, then take one step at a time.
Use `$alice-skills:steer` whenever the user changes their mind.

Multi-session records live in `.work/<name>/`.
`$alice-skills:step` describes each file and who owns what.

## Explaining the flow

Explain the benefit in the user's own words.

- `$alice-skills:spec`  "We'll write down what you want and how you'll know it's done,
  so you won't have to explain it again in later sessions."
  Tell the user to select the skill from the Codex $ menu,
  for example `$alice-skills:spec`.

- `$alice-skills:step`  "We'll pick up where we left off."
  In a new session the user can type the command or just say to continue.
  After `/compact` they don't need to type anything.

- `$alice-skills:steer`  "Just tell me what changed. You don't need a command."

When asked how the skills work, also explain that Codex may ask to hand
checks, reading or implementation to another company's locally installed
coding agent. This sends the project's code to that company.
`delegate` covers when and how.

Speak to the user in their language throughout, including brief notes
between tool calls.
