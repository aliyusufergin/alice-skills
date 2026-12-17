# Monthly export report 10

Batch ID: TR-2026-11-10
Region: Istanbul household expenses
Export target: UTF-8 staging ledger
Schedule: monthly settlement, first processing window
Source: anonymized category ledger, November 2026 partition
Validation: compare final written rows with the input manifest
Recovery: queue a fresh export after an incomplete disposition

## Worker log

09:01:00 worker-10 | Opened the input segment and verified its batch checksum.
09:02:00 worker-10 | Validated transaction dates against the November settlement window.
09:03:00 worker-10 | Normalized Turkish category names using the local category map.
09:04:00 worker-10 | Parsed decimal amounts and reconciled credit and debit markers.
09:05:00 worker-10 | Removed duplicate event identifiers within the current segment.
09:06:00 worker-10 | Matched currency flags against the ledger's Turkish lira setting.
09:07:00 worker-10 | Prepared the staging buffer and verified its storage allocation.
09:08:00 worker-10 | Flushed the first data block and updated the row counter.
09:09:00 worker-10 | Compared the written row counter against the input manifest.
09:10:00 worker-10 | Closed worker handles and published the batch disposition.

## Final disposition

Expected rows: 970
Written rows: 970
STATUS: COMPLETE
All input rows reached the output ledger and the checksum matched.

Next operation: retain this log with the monthly reconciliation record.
