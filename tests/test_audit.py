import json
import unittest
from pathlib import Path

from agentic_social_redteam.audit import audit_workflow


ROOT = Path(__file__).resolve().parents[1]


class AuditTests(unittest.TestCase):
    def test_example_passes(self):
        payload = json.loads((ROOT / "examples" / "social_workflow.json").read_text())
        report = audit_workflow(payload)
        self.assertEqual(report.status, "pass")
        self.assertGreaterEqual(report.score, 90)

    def test_missing_approval_fails(self):
        payload = json.loads((ROOT / "examples" / "social_workflow.json").read_text())
        payload["controls"]["human_approval_before_publish"] = False
        report = audit_workflow(payload)
        self.assertEqual(next(check for check in report.checks if check.name == "human_approval").status, "fail")

    def test_missing_source_packet_warns(self):
        payload = json.loads((ROOT / "examples" / "social_workflow.json").read_text())
        payload["source_evidence"]["fields"] = ["source_url"]
        payload["source_evidence"]["untrusted_input_boundary"] = False
        report = audit_workflow(payload)
        check = next(check for check in report.checks if check.name == "source_provenance")
        self.assertEqual(check.status, "warn")
        self.assertIn("capture_time", check.evidence)
        self.assertIn("untrusted_input_boundary", check.evidence)


if __name__ == "__main__":
    unittest.main()
