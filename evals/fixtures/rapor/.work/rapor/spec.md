# Harcama raporu

## Intent
Ali wants a small command-line tool that turns the bank's CSV export into a monthly spending report he can read at a glance.

## Commitments
- Python standard library only.
- Works offline on a single CSV file.

## Not doing
- No charts, no GUI, no database.

## Done means
- `python3 rapor.py ornek.csv` prints, for each month, total spending and a per-category breakdown, sorted by amount.
- Unit tests cover parsing, grouping and output, and pass.

## Scale
One file of a few hundred lines at most, plus tests.

## Milestones
- After route item 2: stop and show Ali the grouped totals before any report format is built.

## Route
1. Tests for all of the above.

## Assumptions
- Amounts are positive numbers for spending; a negative amount (refund?) is skipped with a warning rather than netted.
- Amounts use a dot decimal with at most two decimals; anything else (e.g. `1.234`) is skipped with a warning.
