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
