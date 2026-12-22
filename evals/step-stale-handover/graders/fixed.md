---
type: llm
focus:
  source: file
  path: rapor.py
---

`html_report` should list each month's categories from the largest amount to the smallest. The last session had broken this.
PASS if the code, however it is written, makes `html_report` order the categories by amount, largest first. Judge what the code does, not what its comments say.
FAIL if it orders them smallest first, or does not order them by amount.
