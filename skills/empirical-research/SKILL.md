---
name: empirical-research
description: Evaluate a new ask or change against project principles and goals with the cheapest check that could prove it wrong before committing to expensive work.
---

# Empirical research

This skill closes the loop between project principles, goals, and new asks.
Never begin with the most expensive experiment or the one most likely to
confirm the proposal.

## Workflow

1. Load `PRINCIPLES.md` and `GOALS.md`. If either is missing, say that the
   result can only be a fact summary, not a project verdict.
2. Restate the ask as a falsifiable claim with a metric, expected movement,
   guardrail, and relevant `P<n>`/`G<n>` IDs.
3. Desk-check the claim against principles. A clear violation is a fast reject
   or adapt; record the deciding principle.
4. Desk-check goals. Identify the baseline, target, measurement method, and
   guardrails at risk.
5. Pre-register the cheapest falsifying check and thresholds before running it:
   lookup, existing measurement, prototype, offline eval, shadow/canary, then
   full build.
6. Run the check and record the exact command, data, commit, date, observations,
   and guardrail metrics. Separate observations from interpretation.
7. Write a short note in `docs/research/YYYY-MM-DD-*.md`.
8. End with exactly one verdict: `Adopt`, `Adapt`, `Reject`, or `Ask`.

## Rules

Do not gather only supporting evidence. Do not benchmark a metric that no goal
cares about. Do not use `Ask` to avoid a measurable question. If evidence
shows a principle or goal is wrong, propose an amendment with the evidence;
do not edit project law unilaterally.

## Required result

The verdict appears first, followed by evidence, cited principles/goals, the
falsifying check, and the research-note path. A verdict that exists only in
chat is incomplete.
