import tempfile
import unittest
from pathlib import Path

from tools import elemental


class ElementalCheckerTests(unittest.TestCase):
    def test_valid_project_with_research_note(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "PRINCIPLES.md").write_text(
                "## P1 — Prefer evidence\n\nChoose evidence over guesses.\n",
                encoding="utf-8",
            )
            (root / "GOALS.md").write_text(
                """### G1 — Reliable decisions

- Metric: valid verdicts
- Baseline: 0
- Target: 1
- Guardrail: no unknown citations
- Method: python check
""",
                encoding="utf-8",
            )
            (root / "docs/research").mkdir(parents=True)
            (root / "docs/research/2026-01-01-test.md").write_text(
                """# Test

P1 and G1 are cited.

**Verdict:** adopt
""",
                encoding="utf-8",
            )
            self.assertEqual(elemental.check(root), [])

    def test_unknown_research_reference_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "PRINCIPLES.md").write_text("## P1 — Rule\n", encoding="utf-8")
            (root / "GOALS.md").write_text(
                "Metric: x\nBaseline: 0\nTarget: 1\nGuardrail: y\nMethod: z\n",
                encoding="utf-8",
            )
            (root / "docs/research").mkdir(parents=True)
            (root / "docs/research/note.md").write_text(
                "P2 G1\n\n**Verdict:** reject\n", encoding="utf-8"
            )
            self.assertIn("unknown principle P2", "\n".join(elemental.check(root)))


if __name__ == "__main__":
    unittest.main()
