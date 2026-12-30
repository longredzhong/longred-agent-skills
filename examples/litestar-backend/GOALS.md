# Project goals

### G1 — Keep the example verifiable

- Metric: example checks passing
- Baseline: 0 before the example is installed
- Target: all checks pass before each release
- Guardrail: no unpinned package dependency
- Method: `python ../../tools/elemental.py check .`
