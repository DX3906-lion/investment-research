import unittest
import pandas as pd
from scripts.market_probe import prepare


class TestProbe(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({k: range(1, 180) for k in
                                ("open", "close", "high", "low", "volume", "turnover")},
                               index=pd.bdate_range("2020-01-01", periods=179))

    def test_sorted_warmup(self):
        out = prepare(self.df.iloc[::-1])
        self.assertEqual(len(out), 120)
        self.assertEqual(out.MA60.iloc[0], 30.5)
        self.assertEqual(out.MA5.iloc[-1], 177)

    def test_reject_short(self):
        with self.assertRaises(ValueError):
            prepare(self.df.iloc[1:])

    def test_reject_duplicates(self):
        with self.assertRaises(ValueError):
            prepare(pd.concat([self.df, self.df.tail(1)]))

    def test_reject_bad_price(self):
        self.df.iloc[-1, 0] = 999
        with self.assertRaises(ValueError):
            prepare(self.df)
