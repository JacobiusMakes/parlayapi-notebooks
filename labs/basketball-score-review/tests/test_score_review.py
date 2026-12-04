import unittest

from score_review import points_lines, review, score_sheet


class ScoreReviewTest(unittest.TestCase):
    def test_all_offered_controls(self):
        # Totals are read from the worked box scores, independently of review().
        totals = {
            "First final": (22, 26), "Corrected final": (21, 25),
            "Overtime in progress": (22, 24), "Overtime points missing": (21, None),
            "Played, scored zero": (0, 0), "Did not play": (None, None),
        }
        self.assertEqual(set(totals), set(score_sheet()))
        for record, (_, played, final, periods, _) in score_sheet().items():
            for scope, total in zip(("Regulation only", "Include overtime"), totals[record]):
                for line in map(float, points_lines()):
                    for side in ("Over", "Under"):
                        with self.subTest(record=record, scope=scope, line=line, side=side):
                            if record == "Did not play":
                                expected = "Did not play"
                            elif total is None:
                                expected = "Incomplete"
                            elif record == "Overtime in progress":
                                expected = "Pending"
                            elif total == line:
                                expected = "Push"
                            elif side == "Over":
                                expected = "Win" if total > line else "Loss"
                            else:
                                expected = "Win" if total < line else "Loss"
                            actual = review(periods, played=played, final=final,
                                            scope=scope, line=line, side=side)
                            self.assertEqual(actual, (total, expected))

    def test_correction_crosses_different_lines_by_scope(self):
        records = score_sheet()
        for side in ("Over", "Under"):
            for scope, expected in [("Regulation only", {"21", "21.5", "22"}),
                                    ("Include overtime", {"25", "25.5", "26"})]:
                changed = set()
                for line in points_lines():
                    args = dict(played=True, final=True, scope=scope, line=float(line), side=side)
                    before = review(records["First final"][3], **args)
                    after = review(records["Corrected final"][3], **args)
                    if before[1] != after[1]:
                        changed.add(line)
                self.assertEqual(changed, expected)

    def test_extra_periods_and_invalid_values(self):
        args = dict(played=True, final=True, scope="Include overtime", line=12, side="Over")
        self.assertEqual(review((2, 3, 4, 3), **args), (12, "Push"))
        self.assertEqual(review((2, 3, 4, 3, 0, 2), **args), (14, "Win"))
        for periods in [(2, 3, 4), (2, 3, 4, None), (2, 3, True, 3), (2, 3, -1, 3)]:
            self.assertEqual(review(periods, **args), (None, "Incomplete"))
