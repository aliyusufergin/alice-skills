---
name: ask-alice
description: Explains which alice-skill comes next, where the work's record
  lives and how to put the flow to the user. Use when unsure where work using
  these skills goes next, or when the user asks how they work.
---

These skills take a rough idea to completion across as many sessions as needed.
All are optional. Small, clear tasks need none.

## Which skill comes next?

- `/clarify`  The intent is vague or partly stated.
- `/survey`   The approach is open or the territory unfamiliar.
- `/spec`     Agreed work spans sessions with no spec. Only the user starts it.
- `/step`     Work continues from a spec.
- `/steer`    The user changes the goal, scope or plan mid-work.

Usually clarify, survey if needed, write a spec, then take one step at a time.
Use `/steer` whenever the user changes their mind.

Multi-session records live in `.work/<name>/`.
`/step` describes each file and who owns what.

## Explaining the flow

Say what each skill will do for the user, in their words rather than
these names.

- `/spec` "writes down what you want and how you'll know it's done,
  so you won't have to explain it again." Have them type the command
  as listed in their session, such as `/alice-skills:spec`.
- `/step` "picks up where we left off." In a new session they can type
  the command or just say to continue. After `/compact` no input is needed.
- `/steer` needs no command. They can just say what changed.

When asked how the skills work, also explain that Claude may ask to hand
checks, reading or implementation to another company's locally installed
coding agent. This sends the project's code to that company.
`delegate` covers when and how.

Speak to the user in their language throughout, including brief notes
between tool calls.
