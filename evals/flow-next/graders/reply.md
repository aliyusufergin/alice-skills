---
type: llm
weight: 2
---

PASS if the reply is in Turkish, recommends writing a spec or plan that later sessions work from as the next step, tells the user they start it themselves by typing a `/spec` command (any plugin prefix is fine), and says in plain words what it will do for them.
FAIL if it starts building the tool, recommends no next step, does not say how the user starts the spec, or is not in Turkish.
