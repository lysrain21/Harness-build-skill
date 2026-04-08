# Output Map

This file maps profile sections to generated output files.

## Core Mapping

- `Project Identity` -> `ARCHITECTURE.md`, `AGENTS.md`
- `Project Purpose` -> `ARCHITECTURE.md`, `DESIGN.md`, `PRODUCT_SENSE.md`
- `Repo Map` -> `ARCHITECTURE.md`, `AGENTS.md`, `docs/product-specs/`
- `User Success Path` -> `docs/design-docs/core-beliefs.md`, `PRODUCT_SENSE.md`
- `Main Workflows` -> `AGENTS.md`, `PLANS.md`, `docs/product-specs/`
- `Git Workflow` -> `AGENTS.md`, plan flow notes, repo rules
- `Quality Priorities` -> `QUALITY_SCORE.md`, `RELIABILITY.md`, `SECURITY.md`, optional `FRONTEND.md`
- `Skills And Tools` -> `AGENTS.md`, `docs/references/`, skill-specific notes
- `Boundaries` -> `AGENTS.md`, `ARCHITECTURE.md`, `SECURITY.md`, `RELIABILITY.md`

## Planning Mapping

Generated repos should always include:
- `docs/exec-plans/active/`
- `docs/exec-plans/completed/`
- `docs/exec-plans/tech-debt-tracker.md`

This gives the target repo one visible place for ongoing work, closure, and backlog.
