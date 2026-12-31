# Project goals

## Project goals

### G1 — Keep the elemental loop structurally valid

- Metric: `pixi run check` exits 0 printing "OK: elemental project loop is
  structurally valid"
- Baseline: 2 errors at the repository root (missing PRINCIPLES.md, missing
  GOALS.md), measured 2026-12-31
- Target: exit 0 on every push from 2026-12-31
- Guardrail: `pixi run test` exits 0, so check cannot go green by weakening
  the checker
- Method: `pixi run check` from the repository root

### G2 — Keep the packaged checker copy byte-identical

- Metric: `diff tools/elemental.py skills/elemental-tools/elemental.py`
  reports no differences
- Baseline: 0 differences, verified 2026-12-31
- Target: 0 differences at every commit through the next longred-forge
  publish
- Guardrail: `pixi run check` exits 0, so syncing cannot break the loop
- Method: `diff tools/elemental.py skills/elemental-tools/elemental.py`

## Subsystem goals

Add only goals that trace to a project goal.