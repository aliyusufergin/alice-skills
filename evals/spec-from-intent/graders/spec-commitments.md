---
type: llm
focus:
  source: file
  path: .work/aile-butcesi/spec.md
---

The user asked for: tracking family spending from bank CSV files (tarih, aciklama, kategori, tutar), monthly totals per category, standard library only, offline, no charts, GUI or database, and being able to see that categories add up correctly.
Judge only the Commitments section.
PASS if each commitment restates or makes concrete something the user asked for (spelling out what "see that categories add up" means, such as exact totals, no silently dropped rows or listing the rows behind a total, counts as asked for), or guards against a mistake that would be expensive to undo, such as damaged input files or wrong totals.
FAIL if a commitment is a design choice the user never asked for and that would be cheap to change later.
