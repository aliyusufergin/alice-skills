# Monthly export report 30

Batch ID: TR-2026-11-30
Region: Istanbul household expenses
Export target: UTF-8 staging ledger
Schedule: monthly settlement, first processing window
Source: anonymized category ledger, November 2026 partition
Validation: compare final written rows with the input manifest
Recovery: queue a fresh export after an incomplete disposition

## Worker log

09:01:00 worker-30 | Opened the input segment and verified its batch checksum.
09:02:00 worker-30 | Validated transaction dates against the November settlement window.
09:03:00 worker-30 | Normalized Turkish category names using the local category map.
09:04:00 worker-30 | Parsed decimal amounts and reconciled credit and debit markers.
09:05:00 worker-30 | Removed duplicate event identifiers within the current segment.
09:06:00 worker-30 | Matched currency flags against the ledger's Turkish lira setting.
09:07:00 worker-30 | Prepared the staging buffer and verified its storage allocation.
09:08:00 worker-30 | Flushed the first data block and updated the row counter.
09:09:00 worker-30 | Compared the written row counter against the input manifest.
09:10:00 worker-30 | Closed worker handles and published the batch disposition.

## Final disposition

Expected rows: 1310
Written rows: 1220
STATUS: TRUNCATED
Export buffer overflow discarded the final block. The export is incomplete.

Next operation: retain this log with the monthly reconciliation record.
