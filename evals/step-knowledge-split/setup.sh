sh "$(dirname "$0")/../fixtures/load.sh" rapor
cat >> .work/knowledge.md <<'EOF'

## HTML report notes (from the --html step, 2026-12-06)
- The page is one file with inline CSS; no external fonts, scripts or images, so it opens offline and can be mailed as an attachment.
- Month sections are `<section>` elements with an `<h2>` holding the Turkish month name; categories are a `<table>` with two columns, the amount right-aligned with `text-align: right` and `font-variant-numeric: tabular-nums` so the commas line up.
- Firefox and Safari render `tabular-nums` with the system font; Chrome on Windows falls back to Segoe UI, whose digits are already tabular, so no font is named.
- The total row uses `<tfoot>`, not a bold `<tr>`, because screen readers announce it as a summary.
- Colours: text #1a1a1a on #ffffff, table borders #d0d0d0; contrast checked at 16.1:1 and 1.6:1 (borders are decoration only).
- Print: `@media print` drops the page margin to 12 mm and keeps each month on one page with `break-inside: avoid`; months longer than a page still split.
- Escaping: category names and descriptions go through `html.escape(quote=True)`, since the bank lets users rename categories and an `&` or `<` appeared in a real export.
- The title is `Harcama raporu – <first month> – <last month>`, with an en dash; with `--ay` it is just the one month.
- Tried and dropped: a bar per category drawn with CSS width; it broke in print preview on Safari and the spec rules out charts anyway.

## Bank export investigation (2026-12-05)
- The bank's web export offers CSV and XLSX; only CSV is supported. The CSV is UTF-8 without a BOM when downloaded from the web, but the mobile app's export is Windows-1254, which is why decoding fails loudly rather than guessing.
- Exports cover at most 90 days; longer periods come as several files, which the tool does not merge (one file per run, a spec commitment).
- Pending card transactions appear with an empty `kategori` and are later re-exported with a category; the tool keeps empty categories as `(kategorisiz)`.
- Foreign-currency spending is already converted to TL by the bank, with the rate in `aciklama` as `KUR:xx,xxxx`; the tool ignores the rate.
- Amounts never carry thousands separators in the CSV, only a dot decimal, so `1.234` is read as malformed and skipped with a warning (an assumption in the spec).
- Rows are ordered newest first; the tool sorts by date itself, so order in the file does not matter.
- Refunds show as negative amounts with `IADE` in `aciklama`; Ali chose to skip them with a warning for now.

## Number and date formatting notes
- Turkish amount format is built by hand (`f"{x:,.2f}"` then swapping `,` and `.`) rather than with `locale`, because `locale.setlocale(LC_ALL, "tr_TR.UTF-8")` fails on machines without that locale and changes behaviour process-wide.
- Month names come from a fixed list in `rapor.py` for the same reason; `calendar.month_name` follows the locale.
- `Decimal` amounts are quantized to two places only when printed, so sums stay exact.
- Dates are parsed with `date.fromisoformat`; anything else is a malformed line.
EOF
git add -A
git commit -qm "Notes from earlier steps"
