import tempfile
import unittest
from datetime import date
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


class ElementalResearchTests(unittest.TestCase):
    def test_research_new_scaffolds_note(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = elemental.research_new(root, "Evaluate a proposed change")
            expected = root / "docs" / "research" / f"{date.today().isoformat()}-evaluate-a-proposed-change.md"
            self.assertEqual(path, expected)
            text = path.read_text(encoding="utf-8")
            self.assertIn("# Research: Evaluate a proposed change", text)
            self.assertIn(f"- Date: {date.today().isoformat()}", text)
            self.assertIn("**Verdict:** <adopt|adapt|reject|ask>", text)

    def test_research_new_same_title_does_not_clobber(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first = elemental.research_new(root, "Same title")
            second = elemental.research_new(root, "Same title")
            self.assertTrue(first.is_file())
            self.assertTrue(second.is_file())
            self.assertEqual(second.stem, f"{first.stem}-2")

    def test_scaffold_fails_check_until_a_real_verdict_is_written(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "PRINCIPLES.md").write_text("## P1 — Rule\n", encoding="utf-8")
            (root / "GOALS.md").write_text(
                "Metric: x\nBaseline: 0\nTarget: 1\nGuardrail: y\nMethod: z\n",
                encoding="utf-8",
            )
            path = elemental.research_new(root, "Evaluate a proposed change")
            errors = "\n".join(elemental.check(root))
            self.assertIn("expected exactly one Verdict", errors)
            path.write_text(
                path.read_text(encoding="utf-8").replace(
                    "**Verdict:** <adopt|adapt|reject|ask>",
                    "**Verdict:** reject",
                ),
                encoding="utf-8",
            )
            self.assertEqual(elemental.check(root), [])


if __name__ == "__main__":
    unittest.main()
