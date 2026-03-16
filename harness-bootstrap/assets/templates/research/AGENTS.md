# AGENTS.md

Start here for `__PROJECT_NAME__`. Treat this file as the map, not the encyclopedia. This scaffold was bootstrapped from the `__TEMPLATE_NAME__` Harness template.

## What This Repo Contains

- Product and domain boundaries: `docs/architecture/index.md`
- Monorepo package map: `docs/architecture/monorepo-map.md`
- Default task flow: `docs/workflows/task-flow.md`
- Cleanup flow: `docs/workflows/cleanup.md`
- Hard rules and invariants: `docs/rules/invariants.md`
- Long-term style and cleanup principles: `docs/rules/golden-principles.md`
- Validation and acceptance checks: `docs/validation/checks.md`
- Debt and cleanup backlog: `docs/quality/debt-log.md`
- Task-specific plans: `plans/active/`

## Default Working Loop

1. Read the task.
2. Read `docs/architecture/index.md` and `docs/architecture/monorepo-map.md` before editing across packages.
3. Read `docs/workflows/task-flow.md` for the expected execution loop.
4. Read `docs/rules/invariants.md` before adding dependencies, changing boundaries, or modifying shared types.
5. Read `docs/rules/golden-principles.md` when doing cleanup or repeated refactoring.
6. Read `docs/validation/checks.md` before finishing the task.
7. If the task is non-trivial, create or update a plan in `plans/active/`.
8. Make the smallest change that satisfies the task.
9. Run validation, capture the result, and update the plan or debt log.

## Source of Truth

- Architecture truth lives in `docs/architecture/`
- Workflow truth lives in `docs/workflows/`
- Rule truth lives in `docs/rules/`
- Validation truth lives in `docs/validation/`
- Quality backlog truth lives in `docs/quality/`
- Current task context lives in `plans/active/`

## Operating Rules

- Prefer reading the mapped docs over guessing.
- Prefer small diffs over broad rewrites.
- Preserve domain boundaries.
- Validate at the boundary of every system.
- Record important decisions in docs or plans, not only in chat.
- If a rule is repeated in review, promote it into docs or automation.
- Record unsafe cleanup findings in `docs/quality/debt-log.md` instead of guessing.

## When To Create A Plan

Create a plan in `plans/active/` when the task:

- touches multiple packages
- changes architecture or schemas
- requires migration steps
- needs rollout or follow-up cleanup
- is likely to take more than one iteration

## Definition Of Done

A task is done only when:

- the change matches the request
- the relevant checks pass
- the plan or docs are updated if behavior changed
- the result is easy for the next agent run to understand
