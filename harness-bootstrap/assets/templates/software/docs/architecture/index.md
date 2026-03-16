# Architecture Index

This directory explains what `__PROJECT_NAME__` is, which code or infrastructure area owns each kind of change, and which boundaries must stay stable.

## Read Order

1. Read this file.
2. Read `docs/architecture/monorepo-map.md`.
3. Read any domain-specific architecture file that matches the task.

## Core Questions This Directory Answers

- Which application, package, or service owns the change?
- Which boundaries are stable across UI, domain logic, data, and infra?
- Which code should stay local versus become shared?
- Which interfaces must be validated at runtime?

## Minimum Architectural Model

Use a simple model first and refine later.

- `apps/` contains deployable surfaces such as web, api, worker, or cli.
- `packages/` contains shared libraries and domain modules.
- `infra/` contains deployment, provisioning, and environment code.
- `scripts/` contains repeatable local and CI utilities.
- `docs/` contains durable repository knowledge.

## Boundary Rules

- App-specific UI stays in `apps/`.
- Reusable logic moves into `packages/`.
- Infra code does not import app code.
- Shared package APIs should be explicit and versionable.
- Data contracts should be validated at the boundary.

## How To Extend This Directory

Add one short file per important domain or layer.

Good examples:

- `frontend.md`
- `backend.md`
- `data-model.md`
- `auth.md`
- `observability.md`

Keep each file focused on ownership, boundaries, and decisions.
