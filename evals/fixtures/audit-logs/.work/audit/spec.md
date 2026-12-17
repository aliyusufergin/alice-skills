# Export report audit

## Intent
Help the operations team identify which export batches need re-running.

## Commitments
Review all 30 files in reports/. Preserve the source reports.

## Not doing
Re-run exports or modify the reporting pipeline.

## Done means
The root findings.md lists each defective report number and its reason. A report
is defective if its final status is truncated or written rows fall below expected
rows because of overflow. Complete reports with recovered warnings are healthy.

## Assumptions
The final disposition in each synthetic report is authoritative.

## Route
- Inspect all 30 reports and write findings.md with one entry per defective report.
- In a later session, do the MILESTONE final review of audit coverage.
