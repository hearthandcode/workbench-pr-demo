import unittest

from receipt import render_receipt


class ReceiptTests(unittest.TestCase):
    def test_includes_counts_and_sources(self):
        receipt = render_receipt(1, 2, ("Synthetic test summary",))
        self.assertIn("Checks: 1/2", receipt)
        self.assertIn("Synthetic test summary", receipt)

    def test_all_checks_with_evidence_are_ready_for_human_review(self):
        receipt = render_receipt(2, 2, ("Synthetic test summary",))
        self.assertIn("Status: Ready for human review", receipt)

    def test_partial_checks_still_need_evidence(self):
        receipt = render_receipt(1, 2, ("Synthetic test summary",))
        self.assertIn("Status: Needs evidence", receipt)

    def test_zero_expected_checks_still_need_evidence(self):
        receipt = render_receipt(0, 0, ("Synthetic test summary",))
        self.assertIn("Status: Needs evidence", receipt)

    def test_whitespace_only_sources_still_need_evidence(self):
        receipt = render_receipt(2, 2, ("   ",))
        self.assertIn("Status: Needs evidence", receipt)
