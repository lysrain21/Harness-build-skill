# Architecture Index

This directory explains how `__PROJECT_NAME__` is organized, which workflow or reference owns each change, and which operating boundaries must stay stable.

## Read Order

1. Read this file.
2. Read `docs/architecture/monorepo-map.md`.
3. Read any workflow- or domain-specific architecture file that matches the task.

## Core Questions This Directory Answers

- Which workflow, reference set, or deliverable owns the change?
- Which materials are source references versus generated deliverables?
- Which steps should be automated versus documented?
- Which approvals, handoffs, or validation points must stay stable?

## Minimum Architectural Model

Use a simple model first and refine later.

- `workflows/` contains durable operating procedures and task flows.
- `references/` contains source material, rules, or canonical background documents.
- `deliverables/` contains reusable templates and finished output structures.
- `automation/` contains scripts, prompts, or repeatable helpers.
- `docs/` contains durable repository knowledge about how the system operates.
- `plans/` contains active task context and archived decisions when the repo grows.

## Boundary Rules

- Canonical references should live in `references/`, not only inside workflow prose.
- Deliverable templates should have a single clear home.
- Automation should support the workflow, not become the only place where the process exists.
- Approval paths and handoffs should be explicit.
- Generated outputs should link back to the source references that justify them.

## How To Extend This Directory

Add one short file per important domain or layer.

Good examples:

- `intake.md`
- `review-loop.md`
- `publishing.md`
- `approvals.md`
- `automation.md`

Keep each file focused on ownership, boundaries, and decisions.
