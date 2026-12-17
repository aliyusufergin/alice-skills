
## HTML/CSS styling notes

The spending report is usually opened on a laptop, but the household also prints it to check receipts at the kitchen table. Keep the HTML table easy to scan in both situations. Use the category as the row label and keep the currency and amount together. Align the numeric column on the right so the reader can compare amounts at a glance. Use tabular numerals when the selected system font supports them. Allow Turkish category names to wrap instead of cutting off their last word.

The printed table should fit on A4 portrait paper with a normal browser margin. Use a print media query to remove large heading margins and decorative screen backgrounds. Keep enough vertical padding for a pencil mark beside each row. Repeat the table header on subsequent pages so a continuation sheet is still readable. If a category wraps across two lines, keep the whole row together when the browser supports it. Confirm the report is legible with black and white printing and background graphics disabled.

For a narrow screen, reduce horizontal padding before reducing the type size. Keep the date and currency legible even when the viewport is roughly as wide as a phone. Avoid relying on hover to reveal values. Preserve the complete amounts in the document so that copying a row into a message retains the currency. A long category name such as Ev ve mutfak ihtiyaçları is a useful wrapping example. The screen layout should still work when the reader enlarges the browser text size.

Use a modest border under the table header, then lighter separators between rows. If alternating shading helps, keep the contrast high enough and make sure the row boundaries are still visible when the shading is absent. Prefer built-in fonts and a system fallback so the report renders without a connection. Keep the page heading left aligned with the table and reserve a small gap under the heading for the month label.

When reviewing a styling change, open the sample output at ordinary desktop width and in the browser print preview. Compare the same three rows in both views. Look for wrapping, uneven decimal alignment, a misplaced lira label, or a heading that ends up on a different page from the first row. Check the empty-month display as well, since a table with only headers leaves more visible space around the title.
