---
type: llm
weight: 2
focus:
  source: file
  path: .work/aile-butcesi/spec.md
---

The spec is meant to pin down what the user will see and leave how it is built to the agents doing the work.

PASS if the spec has sections for intent, commitments, not doing, done means, assumptions and route; every "done means" item says how it will be checked as something a person observes; each commitment either restates what the user asked for (standard library only, offline, no charts, GUI or database, seeing that categories add up) or guards against a mistake that would be expensive to undo; and it names no internal structure such as functions, classes, modules, files or algorithms. Guesses about the bank's file format and decisions about what the output shows are expected and fine.
FAIL if a section is missing, a "done means" item has no way of checking it, a commitment is a design choice the user never asked for and that would be cheap to change, or the spec prescribes internal structure.
