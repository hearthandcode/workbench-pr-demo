import unittest

from receipt import render_receipt


class ReceiptTests(unittest.TestCase):
    def test_includes_counts_and_sources(self):
        receipt = render_receipt(1, 2, ("Synthetic test summary",))
        self.assertIn("Checks: 1/2", receipt)
        self.assertIn("Synthetic test summary", receipt)
