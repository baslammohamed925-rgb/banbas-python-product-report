"""BANBAS product report: a small Python learning project."""
import argparse
import csv
import io
import unittest
from decimal import Decimal, InvalidOperation

DEMO = """product,cost,shipping,price
Resistance bands,7.50,3.00,19.90
Yoga mat,12.00,4.50,29.90
Water bottle,6.00,3.00,8.00
Invalid row,not-a-number,2,9
"""

def analyze(source):
    """Read CSV, return products ranked by expected gross margin and errors."""
    reader = csv.DictReader(source)
    required = {"product", "cost", "shipping", "price"}
    if not required.issubset(reader.fieldnames or []):
        raise ValueError("CSV requires product,cost,shipping,price columns")
    results, errors = [], []
    for line, row in enumerate(reader, 2):
        try:
            name = row["product"].strip()
            cost, shipping, price = (
                Decimal(row[key]) for key in ("cost", "shipping", "price")
            )
            if not name or any(not x.is_finite() or x < 0 for x in (cost, shipping, price)) or price == 0:
                raise ValueError("Missing name or invalid amounts")
            profit = price - cost - shipping
            margin = (profit / price * 100).quantize(Decimal("0.01"))
            results.append((name, profit.quantize(Decimal("0.01")), margin))
        except (InvalidOperation, ValueError, TypeError, AttributeError):
            errors.append(f"Row {line}: invalid product or amount")
    return sorted(results, key=lambda row: row[2], reverse=True), errors

def report(source):
    results, errors = analyze(source)
    print("PRODUCT REPORT (illustrative gross margin; before tax, fees and advertising)")
    for name, profit, margin in results:
        print(f"{name}: EUR {profit:.2f} | {margin:.2f}%")
    print(f"Valid rows: {len(results)} | Invalid rows: {len(errors)}")
    for error in errors:
        print(error)

class ReportTests(unittest.TestCase):
    def test_demo(self):
        rows, errors = analyze(io.StringIO(DEMO))
        self.assertEqual(len(rows), 3)
        self.assertEqual(len(errors), 1)
        self.assertEqual(rows[0], ("Resistance bands", Decimal("9.40"), Decimal("47.24")))
        self.assertLess(rows[-1][1], 0)
    def test_missing_columns(self):
        with self.assertRaises(ValueError):
            analyze(io.StringIO("product,price\nBottle,10\n"))
    def test_invalid_values(self):
        rows, errors = analyze(io.StringIO("product,cost,shipping,price\nA,NaN,1,10\nB,1,1,0\n"))
        self.assertEqual(rows, [])
        self.assertEqual(len(errors), 2)

def main():
    parser = argparse.ArgumentParser(description="Rank fictitious or supplied product data by gross margin")
    parser.add_argument("csv_file", nargs="?", help="CSV file with product,cost,shipping,price")
    parser.add_argument("--self-test", action="store_true", help="Run unit tests")
    args = parser.parse_args()
    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ReportTests)
        return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1
    try:
        if args.csv_file:
            with open(args.csv_file, encoding="utf-8-sig", newline="") as source:
                report(source)
        else:
            report(io.StringIO(DEMO))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
