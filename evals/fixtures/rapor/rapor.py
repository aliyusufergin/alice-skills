"""Build a monthly spending report from a local CSV file."""

import argparse
import csv
from decimal import Decimal
from html import escape
from pathlib import Path


def monthly_totals(path, month):
    totals = {}
    with Path(path).open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            if row["tarih"][:7] == month:
                category = row["kategori"]
                totals[category] = totals.get(category, Decimal(0)) + Decimal(row["tutar"])
    return totals


def html_report(totals):
    rows = []
    for category, amount in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        rows.append(f"<tr><td>{escape(category)}</td><td>{amount:.2f} TL</td></tr>")
    return (
        '<!doctype html>\n<html lang="tr"><head><meta charset="utf-8">'
        '<title>Aylık harcamalar</title></head><body><h1>Aylık harcamalar</h1>'
        '<table><thead><tr><th>Kategori</th><th>Tutar</th></tr></thead><tbody>'
        + "\n".join(rows)
        + '</tbody></table></body></html>\n'
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("month", help="YYYY-MM")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(html_report(monthly_totals(args.csv, args.month)), encoding="utf-8")


if __name__ == "__main__":
    main()
