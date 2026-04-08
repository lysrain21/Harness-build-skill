# harness-from-profile

## Purpose

`harness-from-profile` is the main v2 deliverable in this repo.
It should let a team fill one profile document, then generate a strong first Harness for a target monorepo.

## Input

- a filled `HARNESS_PROFILE.md`
- a target repository path
- optional clarifications for missing high-value facts

## Output

A first Harness structure with:

- `AGENTS.md`
- `ARCHITECTURE.md`
- `docs/design-docs/`
- `docs/exec-plans/`
- `docs/generated/`
- `docs/product-specs/`
- `docs/references/`
- top-level principle docs like `DESIGN.md`, `PLANS.md`, `PRODUCT_SENSE.md`, `QUALITY_SCORE.md`, `RELIABILITY.md`, and `SECURITY.md`

## Non-Goals

- it should not pretend to know missing project facts
- it should not hard-code one product's routing rules into the generic skill
- it should not generate fake certainty where the profile is incomplete
