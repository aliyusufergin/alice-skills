"""Monthly spending report from the bank's CSV export (standard library only)."""
import argparse
import csv
import html
import os
import re
import sys
import tempfile
from collections import defaultdict
from datetime import date
from decimal import Decimal

FIELDS = ["tarih", "aciklama", "kategori", "tutar"]
# Dot decimal, at most two decimals: "1.234" (a Turkish thousands separator) is rejected, not read as 1.234.
AMOUNT = re.compile(r"-?\d+(\.\d{1,2})?")


def parse(lines, warn=None):
    """Return a list of records (tarih: date, aciklama, kategori, tutar: Decimal).

    Malformed lines are skipped; `warn(message)` is called for each one.
    """
    if warn is None:
        warn = lambda msg: print(msg, file=sys.stderr)
    records = []
    reader = csv.reader(lines)
    header = next(reader, None)
    if header is None:
        return records
    if [h.strip() for h in header] != FIELDS:
        raise ValueError(f"unexpected header {header!r}, expected {','.join(FIELDS)}")
    for row in reader:
        lineno = reader.line_num
        if not row or all(not cell.strip() for cell in row):
            continue
        if len(row) != len(FIELDS):
            warn(f"warning: line {lineno}: expected {len(FIELDS)} fields, got {len(row)}; skipped")
            continue
        tarih, aciklama, kategori, tutar = (cell.strip() for cell in row)
        try:
            d = date.fromisoformat(tarih)
        except ValueError:
            warn(f"warning: line {lineno}: bad date {tarih!r}; skipped")
            continue
        if not AMOUNT.fullmatch(tutar):
            warn(f"warning: line {lineno}: bad amount {tutar!r}; skipped")
            continue
        amount = Decimal(tutar)
        if amount < 0:
            warn(f"warning: line {lineno}: negative amount {tutar!r} (refund?); skipped")
            continue
        if not kategori:
            warn(f"warning: line {lineno}: empty category; skipped")
            continue
        records.append({"tarih": d, "aciklama": aciklama, "kategori": kategori, "tutar": amount})
    return records


def group(records):
    """Return {"YYYY-MM": {kategori: total}} with months in ascending order."""
    totals = defaultdict(lambda: defaultdict(Decimal))
    for r in records:
        totals[r["tarih"].strftime("%Y-%m")][r["kategori"]] += r["tutar"]
    return {month: dict(totals[month]) for month in sorted(totals)}


AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran",
         "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]


def ay_adi(month):
    """"2026-09" -> "Eylül 2026"."""
    yil, ay = month.split("-")
    return f"{AYLAR[int(ay) - 1]} {yil}"


def tl(amount):
    """Decimal("4627.16") -> "4.627,16 TL"."""
    s = f"{amount:,.2f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".") + " TL"


def _kategori_anahtari(kategori):
    # All four Turkish/ASCII i forms fold to "i", so "ULASIM", "Ulaşım" and "ulasim"
    # only differ where it matters (ş/s stay distinct).
    for c in "İIı":
        kategori = kategori.replace(c, "i")
    return kategori.lower()


def birlestir(cats):
    """Merge categories that differ only in case; keep the first spelling seen."""
    merged, names = {}, {}
    for kategori, total in cats.items():
        key = _kategori_anahtari(kategori)
        names.setdefault(key, kategori)
        merged[names[key]] = merged.get(names[key], Decimal(0)) + total
    return merged


def text_report(grouped):
    """The screen report: each month with its total, then categories by amount."""
    lines = []
    for month, cats in grouped.items():
        cats = birlestir(cats)
        rows = sorted(cats.items(), key=lambda kv: (-kv[1], kv[0]))
        name_w = max(len(k) for k, _ in rows)
        amounts = [tl(v) for _, v in rows]
        amt_w = max(len(a) for a in amounts + [tl(sum(cats.values()))])
        if lines:
            lines.append("")
        lines.append(f"{ay_adi(month)}  —  Toplam: {tl(sum(cats.values()))}")
        for (kategori, _), amount in zip(rows, amounts):
            lines.append(f"  {kategori:<{name_w}}  {amount:>{amt_w}}")
    return "\n".join(lines)


def html_report(grouped):
    """The same report as one self-contained HTML page.

    Month names and amounts as on screen, but categories keep the bank's spelling (not merged).
    """
    e = html.escape
    parts = []
    for month, cats in grouped.items():
        rows = sorted(cats.items(), key=lambda kv: (-kv[1], kv[0]))
        body = "\n".join(f"<tr><td>{e(k)}</td><td>{e(tl(v))}</td></tr>" for k, v in rows)
        parts.append(f"<section>\n<h2>{e(ay_adi(month))}</h2>\n"
                     f"<p class=\"toplam\">Toplam: {e(tl(sum(cats.values())))}</p>\n"
                     f"<table>\n<tr><th>Kategori</th><th>Tutar</th></tr>\n{body}\n</table>\n</section>")
    content = "\n".join(parts) if parts else "<p>Raporlanacak harcama yok.</p>"
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<title>Harcama raporu</title>
<style>
body {{ font-family: system-ui, sans-serif; max-width: 32rem; margin: 2rem auto; padding: 0 1rem; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ padding: .25rem .5rem; border-bottom: 1px solid #ddd; text-align: left; }}
th:last-child, td:last-child {{ text-align: right; font-variant-numeric: tabular-nums; }}
.toplam {{ font-weight: bold; }}
</style>
</head>
<body>
<h1>Harcama raporu</h1>
{content}
</body>
</html>
"""


def write_html(path, text):
    """Write via a temporary file in the same folder, so a failure never leaves half a file."""
    folder = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=folder, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description="Banka CSV dökümünden aylık harcama raporu.")
    parser.add_argument("dosya", help="bankanın CSV dökümü")
    parser.add_argument("--ay", type=_ay_arg, metavar="YYYY-MM", help="yalnızca bu ayı raporla")
    parser.add_argument("--html", metavar="DOSYA.html",
                        help="raporu ekrana yazmak yerine bu HTML dosyasına yaz (varsa üzerine yazılır)")
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    if args.html is not None:
        # Guard against overwriting the CSV (or any non-HTML file) by a slip of the keyboard.
        if not args.html.lower().endswith((".html", ".htm")):
            parser.error(f"--html dosyasının adı .html ile bitmeli: {args.html!r}")
        if os.path.exists(args.html) and os.path.exists(args.dosya) and os.path.samefile(args.html, args.dosya):
            parser.error("--html girdi dosyasının kendisi olamaz")
    try:
        with open(args.dosya, newline="", encoding="utf-8-sig") as f:
            grouped = group(parse(f))
    except (OSError, UnicodeDecodeError, ValueError) as e:
        print(f"error: {args.dosya}: {e}", file=sys.stderr)
        return 1
    if args.ay:
        grouped = {m: c for m, c in grouped.items() if m == args.ay}
    if args.html is not None:
        try:
            write_html(args.html, html_report(grouped))
        except OSError as e:
            print(f"error: {args.html}: {e}", file=sys.stderr)
            return 1
        print(f"HTML rapor yazıldı: {args.html}")
    elif grouped:
        print(text_report(grouped))
    elif args.ay:
        print(f"{ay_adi(args.ay)} için harcama yok.")
    else:
        print("Raporlanacak harcama yok.")
    return 0


def _ay_arg(value):
    if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", value):
        raise argparse.ArgumentTypeError(f"ay YYYY-MM biçiminde olmalı, örn. 2026-09: {value!r}")
    return value


if __name__ == "__main__":
    sys.exit(main())
