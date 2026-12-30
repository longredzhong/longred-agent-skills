---
name: project-goals
description: Define and maintain measurable project and subsystem success criteria with baselines, targets, guardrails, and exact measurement methods. Use before optimizing, comparing options, or deciding whether work is good enough.
---

# Project goals

A goal is an outcome, not an implementation choice. Every goal must contain:

```text
Metric · Baseline · Target · Guardrail · Method
```

## Workflow

1. Start from the user outcome and read the project before proposing metrics.
2. Define three to five project goals as `### G<n> — Name` with IDs that are
   never reused.
3. Add subsystem goals only when they trace to a project goal.
4. Measure the baseline before setting or judging a target. Never invent a
   baseline.
5. Set a target and a date or milestone.
6. Pair every target with a guardrail; `none`, `N/A`, `TBD`, and `...` are not
   guardrails.
7. Name the exact command, query, fixture corpus, eval set, or dashboard that
   measures the result.
8. Store one canonical file at `GOALS.md` or `docs/GOALS.md`.

## Using goals

Before changing code, state which `G<n>` the change serves, or label it as
cleanup/exploration that serves no goal. Afterward report before/after numbers
and the guardrail. If the target improves while the guardrail regresses, the
work is not done; escalate the trade-off against the project's principles.

Review goals on each release or monthly. Retire achieved goals visibly with a
date and final measurement. Human approval is required for project-level goal
changes.

## Required result

Report a named goal, the measurement method, before/after values, and the
guardrail reading. Do not present an unmeasured target as a result.
