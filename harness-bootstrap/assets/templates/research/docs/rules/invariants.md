# Invariants

These are hard constraints. Optimize within them, not around them.

## Repository Invariants

- Do not guess metric definitions, dataset schemas, or provenance.
- Keep ownership clear across datasets, experiments, analysis, and reports.
- Prefer small diffs over broad rewrites.
- Reuse existing automation before creating new one-off analysis paths.
- Do not manually edit generated outputs unless the repo explicitly requires it.

## Architecture Invariants

- Raw data should remain immutable or clearly replaceable from source.
- Data access and transformation steps should be explicit and inspectable.
- Experiment configs, metrics, and schemas should have a single clear home.
- New dependency edges must be intentional and documented.
- Derived outputs should be reproducible from versioned inputs and commands.

## Quality Invariants

- New behavior should have a validation path.
- Logs, metrics, and experiment notes should be actionable.
- Naming should match nearby conventions.
- Temporary workarounds should be labeled and tracked.
- Reports should link back to the experiments or data they summarize.

## Promotion Rule

If the same review comment appears more than once, convert it into one of:

- a doc update
- a lint rule
- a test
- a script or automation check
