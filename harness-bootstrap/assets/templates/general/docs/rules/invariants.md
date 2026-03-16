# Invariants

These are hard constraints. Optimize within them, not around them.

## Repository Invariants

- Do not guess source material, policy rules, or stakeholder intent when the repo can make it explicit.
- Keep ownership clear across workflows, references, deliverables, and automation.
- Prefer small diffs over broad rewrites.
- Reuse existing templates and automation before creating new local variants.
- Do not silently edit generated outputs without updating their source workflow.

## Architecture Invariants

- Canonical references should have a single clear home.
- Automation should be explicit and inspectable.
- Shared deliverable templates should not fork without a documented reason.
- New dependency edges must be intentional and documented.
- Approval or handoff steps should not live only in chat memory.

## Quality Invariants

- New behavior should have a validation path.
- Logs and errors should be actionable.
- Naming should match nearby conventions.
- Temporary workarounds should be labeled and tracked.
- Deliverables should link back to the references that justify them.

## Promotion Rule

If the same review comment appears more than once, convert it into one of:

- a doc update
- a lint rule
- a test
- a script or automation check
