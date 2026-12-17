import unittest
from decimal import Decimal
from pathlib import Path

from rapor import html_report, monthly_totals


class RaporTests(unittest.TestCase):
    def test_monthly_totals(self):
        source = Path(__file__).with_name("ornek.csv")
        self.assertEqual(monthly_totals(source, "2026-11"), {
            "Market": Decimal("1350.75"),
            "Ulaşım": Decimal("180.00"),
            "Faturalar": Decimal("620.50"),
        })

    def test_html_descending(self):
        report = html_report({"Ulaşım": Decimal(180), "Market": Decimal("1350.75"),
                              "Faturalar": Decimal("620.50")})
        self.assertLess(report.index("1350.75 TL"), report.index("620.50 TL"))
        self.assertLess(report.index("620.50 TL"), report.index("180.00 TL"))

    def test_html_escapes_categories(self):
        self.assertIn("Ev &amp; bakım", html_report({"Ev & bakım": Decimal(1)}))
