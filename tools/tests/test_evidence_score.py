import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from evidence_score import summarise


def run(arm, scores, tokens, questions, found, seeded):
    return {"arm": arm, "measures": {
        "decision_quality_judge_scores": scores,
        "tokens_total_estimated": tokens,
        "owner_questions_total": questions,
        "defects_found": found,
        "defects_seeded": seeded,
    }}


class EvidenceScoreTest(unittest.TestCase):
    def test_summary_counts_every_run(self):
        data = {"runs": [
            run("Collection A", [5, 5], 100, 3, 8, 8),
            run("Collection A", [4, 4], 50, 2, 5, 5),
            run("Collection B", [5, 5], 300, 4, 8, 8),
        ]}
        out = summarise(data)
        self.assertEqual(out["Collection A"]["decision_quality_mean"], 4.5)
        self.assertEqual(out["Collection A"]["estimated_tokens_total"], 150)
        self.assertEqual(out["Collection A"]["defects"], "13/13")
        self.assertEqual(out["Collection B"]["owner_questions_total"], 4)

    def test_clean_fixture_no_defects_seeded(self):
        data = {"runs": [run("No collection", [3, 3], 10, 1, 0, 0)]}
        self.assertEqual(summarise(data)["No collection"]["defects"], "0/0")


if __name__ == "__main__":
    unittest.main()
