---
name: ask-alice
description: Explains which alice-skill comes next, where the work's record lives and how to put the flow to the user. Use when unsure where work using these skills goes next, or when the user asks how they work.
---

These skills take work from a rough idea to done, across as many sessions as it needs. Each one is optional; small, clear work needs none of them.

## Which skill when

| Situation | Skill |
|---|---|
| The intent is vague or only partly said | `/clarify` |
| The approach is open or the territory unfamiliar | `/survey` |
| Agreed work will span sessions and has no spec yet | `/spec`, which only the user can start |
| A spec exists and the work continues | `/step` |
| The user changes the goal, scope or plan of work underway | `/steer` |

The usual path is clarify, then survey if needed, then spec, then step after step, with steer whenever the user changes their mind.

## The record

Work that spans sessions keeps its record in `.work/<name>/`; `/step` describes each file and who owns what.

## Telling the user

Say what a skill will do for them, in their words rather than these names. For example:

- `/spec`: "writes down what you want and how you will know it is done, so later sessions never need it explained again". Tell them to start it by typing the command as their session lists it, such as `/alice-skills:spec`.
- `/step`: "picks up where we left off". In a new session they can start it the same way or just say to continue. After `/compact` they need type nothing.
- `/steer`: they never need to name it; telling you what changed is enough.

When they ask how these skills work, also tell them that Claude may ask to hand checks, reading or implementing to another company's coding agent installed on the machine, which sends the project's code to that company; `delegate` covers when and how.

Speak to the user in their language throughout, including brief notes between tool calls.
