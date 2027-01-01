"""Run from the repository root with python3 -m unittest -v."""
import unittest

from analysis import SALES, bridge
from sewing_margin import INPUTS, rank


class ApparelTests(unittest.TestCase):
    def test_revenue_bridge(self):
        start, effects, end = bridge(SALES)
        self.assertEqual((start, end), (13500, 19500))
        self.assertEqual(effects, {"Volume": -1350, "Mix": 6850, "Price": 500})

    def test_price_only(self):
        _, effects, _ = bridge([("Polo", 10, 20, 10, 22)])
        self.assertEqual(effects, {"Volume": 0, "Mix": 0, "Price": 20})

    def test_no_prior_volume(self):
        with self.assertRaises(ValueError):
            bridge([("Polo", 0, 20, 10, 22)])

    def test_three_hour_contribution(self):
        rows = rank(SALES, INPUTS)
        self.assertEqual(rows[0][0], "Polo")
        totals = {name: rate * 3 for name, _, rate in rows}
        self.assertEqual(totals, {"Polo": 90, "Jacket": 72, "T-shirt": 72})

    def test_faster_jackets_match_polos(self):
        rows = rank(SALES, dict(INPUTS, Jacket=(30, 36)))
        rates = {name: rate for name, _, rate in rows}
        self.assertEqual(rates["Jacket"], rates["Polo"])

    def test_invalid_sewing_inputs(self):
        for pair in [(30, 0), (30, -1), (-1, 45)]:
            with self.subTest(pair=pair), self.assertRaises(ValueError):
                rank(SALES, dict(INPUTS, Jacket=pair))
