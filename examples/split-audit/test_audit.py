import unittest

from audit import audit, make_splits


class SplitAuditTests(unittest.TestCase):
    def test_seeded_comparison(self):
        cases = make_splits()
        counts, example = audit(cases["Random rows"])
        self.assertEqual(counts, (0, 93, 57, 57))
        self.assertEqual(example, [
            (0, "train", "record"),
            (0, "validation", "summary"),
            (0, "test", "table"),
        ])
        self.assertEqual(audit(cases["Grouped sources"]), ((0, 0, 0, 0), []))

    def test_duplicates_within_train_do_not_cross_splits(self):
        counts, example = audit(([(1, "table")] * 3, [], []))
        self.assertEqual(counts, (2, 0, 0, 0))
        self.assertEqual(example, [])

    def test_holdouts_can_overlap_without_training_exposure(self):
        counts, _ = audit(([], [(6, "table")], [(6, "record"), (6, "summary")]))
        self.assertEqual(counts, (0, 1, 0, 0))

    def test_two_test_rows_can_share_one_training_source(self):
        counts, _ = audit(([(1, "record")], [], [(1, "table"), (1, "summary")]))
        self.assertEqual(counts, (0, 1, 0, 2))


if __name__ == "__main__":
    unittest.main()
