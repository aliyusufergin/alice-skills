import io
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path

import rapor

HEADER = "tarih,aciklama,kategori,tutar\n"


def parse_text(text):
    warnings = []
    records = rapor.parse(io.StringIO(text), warn=warnings.append)
    return records, warnings


class ParseTests(unittest.TestCase):
    def test_valid_row(self):
        records, warnings = parse_text(HEADER + "2026-10-05,islem 1,market,88.02\n")
        self.assertEqual(warnings, [])
        self.assertEqual(records, [{"tarih": date(2026, 10, 5), "aciklama": "islem 1",
                                    "kategori": "market", "tutar": Decimal("88.02")}])

    def test_bad_date_skipped_with_warning(self):
        records, warnings = parse_text(HEADER + "2026-10-xx,bozuk satir,market,12.00\n")
        self.assertEqual(records, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("line 2", warnings[0])

    def test_missing_field_skipped_with_warning(self):
        records, warnings = parse_text(HEADER + "2026-11-03,eksik alan,45.10\n")
        self.assertEqual(records, [])
        self.assertEqual(len(warnings), 1)

    def test_bad_amount_skipped(self):
        for bad in ("abc", "", "NaN", "12,50", "1.234", "1e3", "-10.00"):
            records, warnings = parse_text(HEADER + f"2026-10-05,x,market,{bad}\n")
            self.assertEqual(records, [], bad)
            self.assertEqual(len(warnings), 1, bad)

    def test_wrong_header_rejected(self):
        with self.assertRaises(ValueError):
            parse_text("tarih,kategori,aciklama,tutar\n2026-10-05,market,x,1.00\n")

    def test_bom_accepted_by_main(self):
        import tempfile, os, contextlib
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8-sig") as f:
            f.write(HEADER + "2026-10-05,x,market,1.00\n")
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(rapor.main([f.name]), 0)
            self.assertIn("market  1,00 TL", out.getvalue())
        finally:
            os.unlink(f.name)

    def test_quoted_comma_in_description(self):
        records, _ = parse_text(HEADER + '2026-10-05,"a, b",market,1.00\n')
        self.assertEqual(records[0]["aciklama"], "a, b")

    def test_blank_lines_ignored_and_empty_file(self):
        self.assertEqual(parse_text(HEADER + "\n\n"), ([], []))
        self.assertEqual(parse_text(""), ([], []))

    def test_sample_file(self):
        with open(Path(__file__).with_name("ornek.csv"), newline="", encoding="utf-8") as f:
            warnings = []
            records = rapor.parse(f, warn=warnings.append)
        self.assertEqual(len(records), 38)
        self.assertEqual(len(warnings), 2)


class GroupTests(unittest.TestCase):
    def test_groups_by_month_and_category(self):
        records, _ = parse_text(HEADER +
                                "2026-10-05,a,market,1.10\n"
                                "2026-10-20,b,market,2.20\n"
                                "2026-09-01,c,fatura,5.00\n"
                                "2026-10-01,d,fatura,0.70\n")
        grouped = rapor.group(records)
        self.assertEqual(list(grouped), ["2026-09", "2026-10"])
        self.assertEqual(grouped["2026-09"], {"fatura": Decimal("5.00")})
        self.assertEqual(grouped["2026-10"], {"market": Decimal("3.30"), "fatura": Decimal("0.70")})

    def test_sample_totals_match_all_records(self):
        with open(Path(__file__).with_name("ornek.csv"), newline="", encoding="utf-8") as f:
            records = rapor.parse(f, warn=lambda m: None)
        grouped = rapor.group(records)
        self.assertEqual(list(grouped), ["2026-09", "2026-10", "2026-11"])
        self.assertEqual(sum(sum(c.values()) for c in grouped.values()),
                         sum(r["tutar"] for r in records))


class ReportTests(unittest.TestCase):
    def test_month_name(self):
        self.assertEqual(rapor.ay_adi("2026-09"), "Eylül 2026")
        self.assertEqual(rapor.ay_adi("2027-01"), "Ocak 2027")
        self.assertEqual(rapor.ay_adi("2026-12"), "Aralık 2026")

    def test_tl_format(self):
        self.assertEqual(rapor.tl(Decimal("4627.16")), "4.627,16 TL")
        self.assertEqual(rapor.tl(Decimal("88.02")), "88,02 TL")
        self.assertEqual(rapor.tl(Decimal("5")), "5,00 TL")
        self.assertEqual(rapor.tl(Decimal("1234567.5")), "1.234.567,50 TL")
        self.assertEqual(rapor.tl(Decimal("0")), "0,00 TL")

    def test_case_variants_merged(self):
        merged = rapor.birlestir({"Market": Decimal("1.00"), "market": Decimal("2.00"),
                                  "MARKET": Decimal("3.00"), "ULASIM": Decimal("1.00"),
                                  "ulasim": Decimal("1.00"), "fatura": Decimal("4.00")})
        self.assertEqual(merged, {"Market": Decimal("6.00"), "ULASIM": Decimal("2.00"),
                                  "fatura": Decimal("4.00")})

    def test_group_keeps_spellings_apart(self):
        # Merging is for the screen report only; group() keeps the data as written.
        records, _ = parse_text(HEADER + "2026-10-05,a,Market,1.00\n2026-10-06,b,market,2.00\n")
        self.assertEqual(rapor.group(records)["2026-10"],
                         {"Market": Decimal("1.00"), "market": Decimal("2.00")})

    def test_text_report(self):
        grouped = {"2026-09": {"market": Decimal("1338.12"), "restoran": Decimal("1450.24")},
                   "2026-10": {"Market": Decimal("2.00"), "market": Decimal("1.00"),
                               "fatura": Decimal("2.50")}}
        self.assertEqual(rapor.text_report(grouped), "\n".join([
            "Eylül 2026  —  Toplam: 2.788,36 TL",
            "  restoran  1.450,24 TL",
            "  market    1.338,12 TL",
            "",
            "Ekim 2026  —  Toplam: 5,50 TL",
            "  Market  3,00 TL",
            "  fatura  2,50 TL",
        ]))

    def test_main_on_sample(self):
        import contextlib
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(rapor.main([str(Path(__file__).with_name("ornek.csv"))]), 0)
        text = out.getvalue()
        self.assertIn("Eylül 2026  —  Toplam: 4.627,16 TL", text)
        self.assertIn("Ekim 2026  —  Toplam: 7.348,83 TL", text)
        self.assertIn("Kasım 2026  —  Toplam: 3.767,98 TL", text)


class AyFilterTests(unittest.TestCase):
    SAMPLE = str(Path(__file__).with_name("ornek.csv"))

    def run_main(self, *args):
        import contextlib
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = rapor.main([self.SAMPLE, *args])
            except SystemExit as e:
                code = e.code
        return code, out.getvalue(), err.getvalue()

    def test_single_month(self):
        code, out, _ = self.run_main("--ay", "2026-10")
        self.assertEqual(code, 0)
        self.assertIn("Ekim 2026  —  Toplam: 7.348,83 TL", out)
        self.assertNotIn("Eylül", out)
        self.assertNotIn("Kasım", out)

    def test_month_without_data(self):
        code, out, _ = self.run_main("--ay", "2026-01")
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "Ocak 2026 için harcama yok.")

    def test_bad_month_rejected(self):
        for bad in ("2026-13", "2026-9", "eylul", "2026-00"):
            code, out, err = self.run_main("--ay", bad)
            self.assertEqual(code, 2, bad)
            self.assertEqual(out, "", bad)
            self.assertIn("YYYY-MM", err, bad)


class HtmlTests(unittest.TestCase):
    SAMPLE = str(Path(__file__).with_name("ornek.csv"))

    def setUp(self):
        import tempfile
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)

    def run_main(self, *args):
        import contextlib
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = rapor.main(list(args))
            except SystemExit as e:
                code = e.code
        return code, out.getvalue(), err.getvalue()

    def test_turkish_format_and_bank_spelling(self):
        page = rapor.html_report({"2026-10": {"Market": Decimal("2.00"), "market": Decimal("1234.50")}})
        self.assertIn("<h2>Ekim 2026</h2>", page)
        self.assertIn("Toplam: 1.236,50 TL", page)
        # Not merged: both spellings appear as their own rows, larger first.
        self.assertLess(page.index("<td>market</td><td>1.234,50 TL</td>"),
                        page.index("<td>Market</td><td>2,00 TL</td>"))

    def test_escapes_bank_text(self):
        page = rapor.html_report({"2026-10": {"<b>&x": Decimal("1.00")}})
        self.assertIn("&lt;b&gt;&amp;x", page)
        self.assertNotIn("<b>&x", page)

    def test_main_writes_file_instead_of_screen(self):
        out_path = str(Path(self.dir.name) / "rapor.html")
        code, out, _ = self.run_main(self.SAMPLE, "--html", out_path)
        self.assertEqual(code, 0)
        self.assertNotIn("Eylül", out)
        page = Path(out_path).read_text(encoding="utf-8")
        for heading in ("Eylül 2026", "Ekim 2026", "Kasım 2026"):
            self.assertIn(f"<h2>{heading}</h2>", page)
        self.assertIn("Toplam: 4.627,16 TL", page)
        self.assertEqual([p.name for p in Path(self.dir.name).iterdir()], ["rapor.html"])

    def test_with_ay_filter(self):
        out_path = str(Path(self.dir.name) / "ekim.html")
        code, _, _ = self.run_main(self.SAMPLE, "--ay", "2026-10", "--html", out_path)
        self.assertEqual(code, 0)
        page = Path(out_path).read_text(encoding="utf-8")
        self.assertIn("<h2>Ekim 2026</h2>", page)
        self.assertNotIn("Eylül", page)

    def test_refuses_non_html_name_and_input_file(self):
        csv_copy = Path(self.dir.name) / "veri.csv"
        csv_copy.write_bytes(Path(self.SAMPLE).read_bytes())
        before = csv_copy.read_bytes()
        code, _, err = self.run_main(str(csv_copy), "--html", str(csv_copy))
        self.assertEqual(code, 2)
        self.assertIn(".html", err)
        self.assertEqual(csv_copy.read_bytes(), before)

    def test_unwritable_target_reports_error(self):
        code, _, err = self.run_main(self.SAMPLE, "--html",
                                     str(Path(self.dir.name) / "yok" / "rapor.html"))
        self.assertEqual(code, 1)
        self.assertIn("error:", err)


if __name__ == "__main__":
    unittest.main()
