import json
import unittest
from pathlib import Path

import export_agent_surface

ROOT = Path(__file__).resolve().parent.parent

class ExportAgentSurfaceTest(unittest.TestCase):
    def test_curriculum_export_covers_every_guide(self):
        guides = export_agent_surface.curriculum_guides()
        disk = {p.stem for p in (ROOT / "guides").glob("*.md")}
        self.assertEqual({g["slug"] for g in guides}, disk)
        for guide in guides:
            self.assertTrue(guide["outcome"])
            self.assertEqual(set(guide["urls"]), {"en", "zh", "ja", "pt"})
            self.assertIn(guide["stage"], {"Stage 0 · Foundations", "Stage 1 · Operate", "Stage 2 · Scale", "Stage 3 · Field wisdom"})

    def test_generated_llms_points_at_machine_surfaces(self):
        text = (ROOT / "docs/llms.txt").read_text(encoding="utf-8")
        for needle in ("registry.json", "curriculum.json", "feed.xml", "sitemap.xml"):
            self.assertIn(needle, text)

if __name__ == "__main__":
    unittest.main()
