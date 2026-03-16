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
