# Task Flow

Use this default loop unless a task-specific workflow overrides it.

## Default Execution Loop

1. Understand the request and restate the target change.
2. Find the owning dataset, experiment, or analysis area from `docs/architecture/monorepo-map.md`.
3. Create a plan in `plans/active/` if the task is non-trivial.
4. Reproduce the issue, rerun the relevant step, or inspect the current outputs.
5. Identify the smallest correct change.
6. Implement the change.
7. Run the relevant checks from `docs/validation/checks.md`.
8. Record what changed, what was rerun, and any follow-up work.

## Investigation Flow

1. Reproduce the surprising result or data issue.
2. Identify the failing assumption, data boundary, or metric definition.
3. Add or update a focused check if practical.
4. Implement the fix.
5. Re-run the relevant experiment, analysis, or metric calculation.
6. Document any provenance or invariant gap that the issue exposed.

## Pipeline Change Flow

1. Confirm the acceptance criteria.
2. Identify which dataset, experiment, or report layer owns the change.
3. Prefer extending existing experiment structure over inventing a parallel flow.
4. Add validation for reproducibility, metrics, or output shape.
5. Update docs if the change affects operators, reviewers, or downstream consumers.

## Escalation Triggers

Pause and ask for clarification when:

- the task conflicts with an invariant
- ownership is unclear across domains
- the request implies destructive data changes or result invalidation
- the acceptance criteria are ambiguous
