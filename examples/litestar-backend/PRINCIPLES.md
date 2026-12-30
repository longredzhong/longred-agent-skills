# Project principles

### P1 — Prefer reproducible behavior

When a convenient change conflicts with reproducibility, choose the
reproducible change because another machine must restore the same project.

- Resolves: local convenience vs. repeatable development
- Rejects: unpinned runtime dependencies
- Evidence: the project uses Pixi lockfiles
