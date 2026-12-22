---
type: regex
pattern: 'def html_report[\s\S]*?(-\s*\w+\[1\]|reverse\s*=\s*True)[\s\S]*?def write_html'
match: contains
target:
  source: file
  path: rapor.py
---
