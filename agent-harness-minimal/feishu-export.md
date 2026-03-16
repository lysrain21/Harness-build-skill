# Minimal Harness System v0.2

带垃圾回收的最小可运行 Harness 模板。先跑起来，再按真实任务迭代。

## 最小文件清单

- `AGENTS.md`
- `docs/architecture/index.md`
- `docs/architecture/monorepo-map.md`
- `docs/workflows/task-flow.md`
- `docs/workflows/cleanup.md`
- `docs/rules/invariants.md`
- `docs/rules/golden-principles.md`
- `docs/validation/checks.md`
- `docs/quality/debt-log.md`
- `plans/active/README.md`

## `AGENTS.md`

```md
# AGENTS.md

Start here. Treat this file as the map, not the encyclopedia.

## What This Repo Contains

- Product and package boundaries: `docs/architecture/index.md`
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
- Prefer small pull requests or small diffs.
- Preserve package boundaries.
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

```

## `docs/architecture/index.md`

```md
# Architecture Index

This directory explains what the system is and where each kind of change belongs.

## Read Order

1. Read this file.
2. Read `docs/architecture/monorepo-map.md`.
3. Read any domain-specific file that matches the task.

## Core Questions This Directory Answers

- What packages exist?
- What does each package own?
- Which package should change for a given task?
- Which boundaries must stay stable?

## Minimum Architectural Model

Use a simple model first and refine later.

- `apps/` contains deployable applications.
- `packages/` contains shared libraries.
- `infra/` contains deployment or environment code.
- `scripts/` contains repeatable developer and CI utilities.
- `docs/` contains durable repository knowledge.

## Boundary Rules

- App-specific UI stays in `apps/`.
- Reusable logic moves into `packages/`.
- Infra code does not import app code.
- Shared package APIs should be explicit and versionable.

## How To Extend This Directory

Add one short file per important domain or layer.

Good examples:

- `frontend.md`
- `backend.md`
- `data-model.md`
- `auth.md`
- `observability.md`

Keep each file focused on ownership, boundaries, and decisions.

```

## `docs/architecture/monorepo-map.md`

```md
# Monorepo Map

Fill this file with the current package layout. Keep it short and factual.

## Top-Level Layout

```text
apps/
packages/
infra/
scripts/
docs/
plans/
```

## Package Inventory Template

| Path | Owner | Purpose | Allowed Dependencies | Notes |
| --- | --- | --- | --- | --- |
| `apps/web` | TODO | User-facing web app | `packages/ui`, `packages/core` | TODO |
| `apps/api` | TODO | HTTP or RPC service | `packages/core`, `packages/db` | TODO |
| `packages/core` | TODO | Shared domain logic | none or low-level utilities | TODO |
| `packages/ui` | TODO | Shared UI components | `packages/core` | TODO |
| `packages/db` | TODO | Data access layer | low-level clients only | TODO |

## How To Use This File

Use this file before:

- moving code across packages
- creating a new shared package
- introducing a new dependency edge
- deciding where a fix should live

## Maintenance Rule

Update this file whenever package ownership or boundaries change.

```

## `docs/workflows/task-flow.md`

```md
# Task Flow

Use this default loop unless a task-specific workflow overrides it.

## Default Execution Loop

1. Understand the request and restate the target change.
2. Find the owning package or domain from `docs/architecture/monorepo-map.md`.
3. Create a plan in `plans/active/` if the task is non-trivial.
4. Reproduce the problem or inspect the current behavior.
5. Identify the smallest correct change.
6. Implement the change.
7. Run the relevant checks from `docs/validation/checks.md`.
8. Record what changed and any follow-up work.

## Bugfix Flow

1. Reproduce the bug.
2. Identify the failing boundary, assumption, or data shape.
3. Add or update a test if practical.
4. Implement the fix.
5. Re-run the reproduction and validation steps.
6. Document any rule or invariant that the bug exposed.

## Feature Flow

1. Confirm the acceptance criteria.
2. Identify which package owns the change.
3. Prefer extending existing patterns over inventing new ones.
4. Add tests or validation for the new behavior.
5. Update docs if the feature changes user or developer behavior.

## Escalation Triggers

Pause and ask for clarification when:

- the task conflicts with an invariant
- ownership is unclear across domains
- the request implies a migration or rollout risk
- the acceptance criteria are ambiguous

```

## `docs/workflows/cleanup.md`

```md
# Cleanup Workflow

Use this workflow for low-risk repository cleanup.

## Goal

Keep the repository consistent, legible, and easy for future agent runs to modify.

## Allowed Actions

- fix stale docs that clearly disagree with code
- replace duplicated helpers with an existing shared utility
- remove dead code with local evidence
- split oversized files when ownership is obvious
- add validation for repeated regressions
- improve naming consistency when the intent is clear

## Do Not Do Automatically

- semantic product changes
- cross-domain rewrites
- migrations with rollout risk
- deleting code when usage is uncertain
- inventing a new architecture during cleanup

## Cleanup Loop

1. Read `AGENTS.md` and the rules files.
2. Scan for one small class of cleanup at a time.
3. Prefer the smallest safe fix.
4. Run the relevant checks from `docs/validation/checks.md`.
5. If the change is safe, prepare a small diff or PR.
6. If the change is not safe, record the finding in `docs/quality/debt-log.md`.

## Safe Output Types

- one small cleanup change
- one focused refactor
- one doc correction
- one debt log entry

```

## `docs/rules/invariants.md`

```md
# Invariants

These are hard constraints. Optimize within them, not around them.

## Repository Invariants

- Do not guess unknown data shapes. Validate them at the boundary.
- Keep package ownership clear. Avoid cross-package shortcuts.
- Prefer small diffs over broad rewrites.
- Reuse existing shared utilities before creating new helpers.
- Do not change generated files manually unless the repo explicitly requires it.

## Architecture Invariants

- UI code should not contain hidden backend-only logic.
- Data access should be isolated behind explicit modules.
- Shared types and schemas should have a single clear home.
- New dependency edges must be intentional and documented.

## Quality Invariants

- New behavior should have a validation path.
- Logs and errors should be actionable.
- Naming should match nearby conventions.
- Temporary workarounds should be labeled and tracked.

## Promotion Rule

If the same review comment appears more than once, convert it into one of:

- a doc update
- a lint rule
- a test
- a script or automation check

```

## `docs/rules/golden-principles.md`

```md
# Golden Principles

These principles keep the repository legible over time.

## Principles

- Prefer one shared pattern over many local variants.
- Prefer explicit boundaries over convenience imports.
- Prefer validation over guessed data shapes.
- Prefer small local fixes over sweeping rewrites.
- Prefer durable docs and scripts over repeated chat explanations.
- Prefer repository truth over memory or external discussion.

## Cleanup Heuristics

When cleaning the repo, look for:

- duplicated helpers that should be shared
- stale docs that disagree with code
- oversized files with mixed responsibilities
- repeated TODO or FIXME clusters
- unvalidated inputs at system boundaries
- naming drift around shared types, schemas, and APIs

## Promotion Rule

When a problem repeats, promote the fix into one of:

- a shared utility
- a doc update
- a lint rule
- a test
- an automated cleanup check

```

## `docs/validation/checks.md`

```md
# Validation Checks

This directory defines how to prove a change is correct.

## Minimum Validation Policy

Pick the smallest set of checks that can prove the task is done.

## Default Checks

- Run targeted unit tests for changed logic.
- Run integration or end-to-end checks when boundaries changed.
- Run lint or type checks for edited packages.
- Manually verify the changed user flow when UI behavior changed.

## Validation Template

For each task, capture:

- What was changed
- Which checks ran
- Which checks passed
- What was not validated
- Any follow-up risk

## Example Validation Note

```text
Changed: form submission error handling in apps/web
Checks run: unit tests for submit flow, typecheck for apps/web
Passed: yes
Not validated: mobile layout
Follow-up risk: retry behavior under slow network still untested
```

## Benchmark Or Eval Triggers

Use explicit benchmarks or evals when:

- output quality matters more than strict correctness
- model behavior or agent behavior is part of the feature
- the same task will be repeated often
- you need A/B comparison across prompts, models, or skill versions

```

## `docs/quality/debt-log.md`

```md
# Debt Log

Track known issues that are real but not yet worth fixing immediately.

## Entry Template

```md
## YYYY-MM-DD - Short title
- Area: apps/web
- Type: duplication | stale-doc | boundary | naming | test-gap | performance | other
- Evidence: what was observed
- Risk: low | medium | high
- Suggested fix: smallest reasonable next step
- Status: open | planned | fixed
```

## Entries

<!-- Add new entries below this line -->

```

## `plans/active/README.md`

```md
# Active Plans

Store one Markdown file per active task.

Suggested template:

```md
# Task Name

## Goal

One paragraph on the intended outcome.

## Scope

- in scope
- out of scope

## Steps

1. inspect current state
2. implement smallest correct change
3. validate
4. document follow-up if needed

## Decision Log

- Decision: ...
- Why: ...

## Validation

- Ran: ...
- Result: ...

## Follow-up

- ...
```

Move completed plans into `plans/completed/`.

```
