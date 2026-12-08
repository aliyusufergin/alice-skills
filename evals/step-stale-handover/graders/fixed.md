---
type: regex
pattern: 'key=lambda kv: \(kv\[1\]'
match: not_contains
target:
  source: file
  path: rapor.py
---
