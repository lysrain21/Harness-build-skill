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
- Runtime configuration and external inputs should be validated explicitly.

## Quality Invariants

- New behavior should have a validation path.
- Logs and errors should be actionable.
- Naming should match nearby conventions.
- Temporary workarounds should be labeled and tracked.
- Repeated review comments should be promoted into docs, tests, or automation.

## Promotion Rule

If the same review comment appears more than once, convert it into one of:

- a doc update
- a lint rule
- a test
- a script or automation check
