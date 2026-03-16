# Task Flow

Use this default loop unless a task-specific workflow overrides it.

## Default Execution Loop

1. Understand the request and restate the target change.
2. Find the owning workflow, reference set, or deliverable from `docs/architecture/monorepo-map.md`.
3. Create a plan in `plans/active/` if the task is non-trivial.
4. Reproduce the issue or inspect the current workflow output.
5. Identify the smallest correct change.
6. Implement the change.
7. Run the relevant checks from `docs/validation/checks.md`.
8. Record what changed, what was validated, and any follow-up work.

## Request Flow

1. Restate the request as an expected deliverable or workflow outcome.
2. Identify the failing reference, workflow step, or handoff.
3. Add or update a focused validation step if practical.
4. Implement the fix.
5. Re-run the relevant automation or manually walk the changed workflow.
6. Document any rule or invariant that the issue exposed.

## Workflow Change Flow

1. Confirm the acceptance criteria.
2. Identify which workflow or deliverable layer owns the change.
3. Prefer extending the existing process over inventing a parallel one.
4. Add validation for the changed automation, checklist, or deliverable.
5. Update docs if the change affects operators, reviewers, or consumers.

## Escalation Triggers

Pause and ask for clarification when:

- the task conflicts with an invariant
- ownership is unclear across domains
- the request implies a policy, approval, or rollout risk
- the acceptance criteria are ambiguous
