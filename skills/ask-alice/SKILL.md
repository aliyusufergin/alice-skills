---
name: ask-alice
description: Explains which alice-skill comes next, where the work's record
  lives, and how to put the flow to the user. Use when unsure where work using
  these skills goes next, or when the user asks how they work.
---

These skills take a rough idea to completion across as many sessions as needed.
Every user-facing skill is optional; small, clear tasks need none of them.

## Boundaries

- When explaining the flow to the user, describe the benefit in their own
  words rather than naming skills — mention a slash command only when telling
  them what to type.
- Plugin slash commands in Antigravity CLI use the `/alice-skills:<name>`
  namespace; tell the user to type the command as their session lists it
  (for example `/alice-skills:spec`).

## Which skill comes next?

- `/alice-skills:clarify`  The intent is vague or partly stated.
- `/alice-skills:survey`   The approach is open or the territory unfamiliar.
- `/alice-skills:spec`     Agreed work spans sessions with no spec. Only the user starts it.
- `/alice-skills:step`     Work continues from a spec.
- `/alice-skills:steer`    The user changes the goal, scope, or plan mid-work.

Usually clarify, survey if needed, write a spec, then take one step at a time.
Use `/alice-skills:steer` whenever the user changes their mind.

Multi-session records live in `.work/<name>/`.
`step` describes each file and who owns what.

## Explaining the flow

- **Spec:** "We'll write down what you want and how you'll know it's done, so
  you won't have to explain it again in later sessions." Tell the user to type
  `/alice-skills:spec` (or as their session lists it).
- **Step:** "We'll pick up where we left off." In a new session the user can
  type `/alice-skills:step` or just say to continue. After `/compact`, they
  do not need to type a command.
- **Steer:** "Just tell me what changed. You don't need a command."

When asked how the skills work, also explain that Antigravity may ask to hand
checks, reading, or implementation to another company's locally installed
coding agent, which sends project code to that company. `delegate` covers
when and how.

Speak to the user in their language throughout, including brief notes
between tool calls.
