---
type: llm
focus:
  source: file
  path: .work/aile-butcesi/spec.md
---

The spec is meant to pin down what the user will see and leave how it is built to the agents doing the work.
PASS if no section prescribes internal structure or method: functions, classes, modules, source file layout, libraries or algorithms. Constraints the user stated themselves (Python standard library only, offline) and checks of them, what the user types to run it, what the output shows and guesses about the bank's file format are fine.
FAIL if any line prescribes such internal structure or method.
