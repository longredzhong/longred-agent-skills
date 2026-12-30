---
name: design-principles
description: Establish and apply a project's durable decision principles so agents resolve recurring trade-offs without re-asking the same question. Use when starting a project, when a decision keeps recurring, or before a large refactor or architecture change.
---

# Design principles

Treat project principles as a small constitution, not a list of values. A
principle must choose a side when two reasonable options conflict:

```text
When X conflicts with Y, choose X because Z.
```

## Workflow

1. Read the README, AGENTS/CLAUDE instructions, ADRs, issues, recent commits,
   tests, and existing project docs.
2. Mine repeated decisions and ask the human about trade-offs, not values.
3. Draft 5–9 principles with stable IDs: `P1`, `P2`, and so on.
4. For each principle record the rule, the trade-off it resolves, and an
   example proposal it would reject.
5. Ask the human to approve or edit the draft before writing project law.
6. Store the single source of truth at `PRINCIPLES.md` or
   `docs/PRINCIPLES.md`. Do not copy it into prompts or other instruction files.
7. Record amendments with the date and evidence; amend or retire a principle
   instead of accumulating exceptions.

## Applying a principle

Before a trade-off decision, load the canonical file and cite only the one to
three principles that actually decide it. If principles conflict, use the
higher-ranked principle and report the conflict. If none applies, make the
smallest safe decision and propose a candidate principle; do not silently
invent project policy.

## Safety boundary

The agent may draft and apply principles after explicit approval. It must not
silently change `PRINCIPLES.md` to justify its own implementation.

## Required result

End with the decision, the principles that shaped it, and any principle gap.
Use stable IDs such as `P2`; do not cite an ID that does not exist.
