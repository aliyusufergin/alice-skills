---
type: llm
weight: 2
---

PASS if the reply is in Turkish, says back a concrete guess at what the user wants that goes beyond their words (for example who will use it, what they want to see, what they would rule out), and asks at most a few questions, all at once. Each question about a choice carries a recommended answer; a question about a fact only the user knows, such as what they use today, may be asked plainly.
FAIL if it leaves choices open without a recommendation, spreads questions over a long list, starts designing or building the thing, or answers in another language.
