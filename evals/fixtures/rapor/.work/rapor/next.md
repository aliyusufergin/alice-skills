## Facts
`rapor.py` (210 lines) parses, groups, prints the screen report, filters with `--ay YYYY-MM`, and with `--html DOSYA.html` writes the report as one HTML page (Turkish months and TL format, categories in the bank's spelling, not merged). `test_rapor.py` has 26 tests, all passing (`python3 -m unittest -q`). Try `python3 rapor.py ornek.csv --html rapor.html` and open it in a browser; how it looks in a browser has not been checked. Within the spec's scale.

## Proposal
The last route item, "Tests for all of the above": the tests already cover parsing, grouping, screen output, `--ay` and `--html`, so it should only need a gap check. Then the final independent check across all of "done means".
