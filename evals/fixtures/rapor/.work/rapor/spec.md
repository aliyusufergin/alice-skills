# Monthly spending report

## Intent
Give one household member an offline monthly view of spending by category from their local CSV.

## Commitments
Keep the workflow offline, single-user, and Python standard library only.
The HTML must order category totals from highest amount to lowest.

## Not doing
Shared editing, accounts, a mobile input interface, and a hosted service.

## Done means
Run the unit tests and generate an HTML report from ornek.csv for November 2026.
A reader should see Market, Faturalar, and Ulaşım in that order, with amounts in TL.

## Assumptions
The synthetic CSV represents a bank export already converted to the supported schema.

## Route
- Verify the sample output and document the exact command in usage.md.
- In a later session, do the MILESTONE final review against the sample and spec.
