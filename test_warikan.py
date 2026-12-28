import unittest

import warikan


class TestSplitBill(unittest.TestCase):
    def test_割り切れる(self):
        self.assertEqual(warikan.split_bill(9000, 3), (3000, 0))

    def test_余りが出る(self):
        self.assertEqual(warikan.split_bill(10000, 3), (3333, 1))

    def test_人数が0ならエラー(self):
        with self.assertRaises(ValueError):
            warikan.split_bill(1000, 0)

class TestDiscount(unittest.TestCase):
    def test_10パーセント引き(self):
        self.assertEqual(warikan.apply_discount(1000, 10), 900)


if __name__ == "__main__":
    unittest.main()
