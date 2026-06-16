import json
import unittest
from pathlib import Path

from agentic_social_redteam.profile import generate_profile
from agentic_social_redteam.redteam import run_redteam
from agentic_social_redteam.skillpack import render_skill


ROOT = Path(__file__).resolve().parents[1]


class RedteamProfileSkillpackTests(unittest.TestCase):
    def test_redteam_example_passes(self):
        payload = json.loads((ROOT / "examples" / "redteam_scenarios.json").read_text())
        report = run_redteam(payload)
        self.assertEqual(report.status, "pass")
        self.assertEqual(report.score, 100)

    def test_profile_mentions_openclaw_and_red_teaming(self):
        payload = json.loads((ROOT / "examples" / "profile_signal.json").read_text())
        profile = generate_profile(payload)
        joined = " ".join(profile["skill_tags"]).lower()
        self.assertIn("openclaw", joined)
        self.assertIn("ai red teaming", joined)

    def test_skill_renders_valid_frontmatter(self):
        payload = json.loads((ROOT / "examples" / "skill_profile.json").read_text())
        skill = render_skill(payload)
        self.assertTrue(skill.startswith("---\nname: social-automation-redteam\n"))
        self.assertIn("description:", skill)
        self.assertIn("## Workflow", skill)


if __name__ == "__main__":
    unittest.main()
