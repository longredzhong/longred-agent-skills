---
name: elemental-tools
description: Validate and scaffold PRINCIPLES.md, GOALS.md, and research verdicts for the Longred project-development skills.
---

# Elemental tools

Use `elemental.py` when the project has the three project-development skills
installed and needs a structural check. The tool is intentionally local and
standard-library-only.

```bash
python3 elemental.py init .
python3 elemental.py check .
python3 elemental.py research new "Evaluate a proposed change" .
python3 elemental.py audit .
```

`research new` writes `docs/research/YYYY-MM-DD-<slug>.md` from the
research-note template. The scaffold carries a placeholder verdict and fails
`check` until exactly one real `**Verdict:**` replaces it.

The checker validates structure and references. It does not decide whether a
principle is wise, whether a target is sufficient, or whether research evidence
is true. Those remain human review responsibilities.
