# Monorepo Map

Fill this file with the real package and service layout for `__PROJECT_NAME__`. Keep it short and factual.

## Top-Level Layout

```text
apps/
packages/
infra/
scripts/
docs/
plans/
```

## Package Inventory

| Path | Owner | Purpose | Allowed Dependencies | Notes |
| --- | --- | --- | --- | --- |
| `apps/web` | TODO | User-facing application | `packages/ui`, `packages/core` | replace or delete if not present |
| `apps/api` | TODO | HTTP or RPC service | `packages/core`, `packages/db` | replace or delete if not present |
| `apps/worker` | TODO | Background jobs or async processing | `packages/core`, `packages/db` | optional |
| `packages/core` | TODO | Shared domain logic | low-level utilities only | replace with real shared domain packages |
| `packages/ui` | TODO | Shared UI components | `packages/core` | optional |
| `packages/db` | TODO | Data access layer | low-level clients only | optional |
| `infra/` | TODO | Deployment or environment code | external tooling only | document key boundaries |

## How To Use This File

Use this file before:

- moving code across packages
- creating a new shared package
- introducing a new dependency edge
- deciding where a fix should live

## Maintenance Rule

Update this file whenever package ownership or boundaries change.
