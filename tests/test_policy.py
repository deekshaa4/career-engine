import copy
import json
import unittest
from pathlib import Path
from src.check_application import CHECKS, decide

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "examples/assessment.json").read_text())


class TestPolicy(unittest.TestCase):
    def setUp(self):
        self.data = copy.deepcopy(FIXTURE)

    def test_assessment_only_never_drafts(self):
        result = decide(self.data)
        self.assertEqual(result["verdict"], "YAY")
        self.assertFalse(result["draft_allowed"])

    def test_identity_mismatch(self):
        self.data["profile_candidate"] = "demo-b"
        with self.assertRaisesRegex(ValueError, "candidate mismatch"):
            decide(self.data)

    def test_cross_candidate_evidence(self):
        self.data["evidence"][0]["candidate"] = "demo-b"
        with self.assertRaisesRegex(ValueError, "evidence candidate mismatch"):
            decide(self.data)

    def test_hard_failure_overrides_score(self):
        self.data.update(output="files", hard_gates={"eligibility": "fail"})
        self.assertEqual(decide(self.data)["verdict"], "NAY")
        self.assertFalse(decide(self.data)["draft_allowed"])

    def test_unknown_hard_gate(self):
        self.data.update(output="amendments", hard_gates={"eligibility": "unknown"})
        self.assertEqual(decide(self.data)["verdict"], "CONDITIONAL YAY")
        self.assertFalse(decide(self.data)["draft_allowed"])

    def test_unverified_essential_evidence(self):
        self.data["output"] = "amendments"
        self.data["evidence"][0]["status"] = "unknown"
        self.assertFalse(decide(self.data)["draft_allowed"])

    def test_transferable_essential_requires_confirmation(self):
        self.data["output"] = "amendments"
        self.data["evidence"][0]["status"] = "transferable"
        self.assertFalse(decide(self.data)["draft_allowed"])

    def test_confirmed_essential_gap(self):
        self.data["output"] = "files"
        self.data["evidence"][0]["status"] = "gap"
        self.assertEqual(decide(self.data)["verdict"], "NAY")

    def test_score_bounds(self):
        self.data["scores"]["duties"] = 41
        with self.assertRaisesRegex(ValueError, "score outside"):
            decide(self.data)

    def test_missing_output(self):
        del self.data["output"]
        with self.assertRaisesRegex(ValueError, "output choice"):
            decide(self.data)

    def test_final_format_regression(self):
        self.data.update(output="google_docs", final_checks={k: True for k in CHECKS})
        self.data["final_checks"]["hierarchy"] = False
        result = decide(self.data)
        self.assertTrue(result["draft_allowed"])
        self.assertFalse(result["document_assertions_complete"])
        self.assertEqual(result["document_checks_outstanding"], ["hierarchy"])

    def test_missing_link_check(self):
        self.data.update(output="files", final_checks={k: True for k in CHECKS if k != "header_links"})
        self.assertFalse(decide(self.data)["document_assertions_complete"])

    def test_assertions_complete_not_human_approval(self):
        self.data.update(output="files", final_checks={k: True for k in CHECKS})
        result = decide(self.data)
        self.assertTrue(result["document_assertions_complete"])
        self.assertTrue(result["human_review_required"])

    def test_malformed_check(self):
        self.data["final_checks"] = {"font": "yes"}
        with self.assertRaisesRegex(ValueError, "true, false or null"):
            decide(self.data)

    def test_false_input_type(self):
        self.data["scores"]["tools"] = True
        with self.assertRaises(ValueError):
            decide(self.data)


if __name__ == "__main__":
    unittest.main()
