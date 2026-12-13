import unittest

from domain import EXAMPLE, analyse


class ClaimTests(unittest.TestCase):
    def test_changed_version_and_later_review(self):
        result = analyse(EXAMPLE)
        self.assertEqual(len(result["literal_differences"]), 2)
        self.assertEqual(len(result["date_review"]), 2)

    def test_missing_pinpoint_and_bad_date(self):
        result = analyse(dict(EXAMPLE, claim=dict(EXAMPLE["claim"], exact_pinpoint=" ",
                                                   verified_on="2025-02-29")))
        self.assertEqual(result["missing"], ["claim.exact_pinpoint"])
        self.assertIn("claim.verified_on", result["date_review"][0])

    def test_matching_metadata(self):
        source = dict(EXAMPLE["source"], version="v1", url=EXAMPLE["claim"]["source_url"])
        claim = dict(EXAMPLE["claim"], verified_on=source["verified_on"])
        result = analyse(dict(claim=claim, source=source))
        self.assertFalse(result["literal_differences"] or result["date_review"] or result["missing"])
