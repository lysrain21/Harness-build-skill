# Validation Checks

This directory defines how to prove a change is correct.

## Minimum Validation Policy

Pick the smallest set of checks that can prove the task is done.

## Default Checks

- Re-run the smallest experiment, analysis step, or metric computation that proves the change.
- Compare key outputs, metrics, or summary tables before and after the change.
- Run lint, type, or environment checks for edited automation code when applicable.
- Manually verify the changed report, notebook, or result narrative when human interpretation matters.
- Confirm that provenance and input references remain discoverable.

## Validation Template

For each task, capture:

- What was changed
- Which checks ran
- Which checks passed
- What was not validated
- Any follow-up risk

## Example Validation Note

```text
Changed: baseline evaluation metric aggregation in experiments/baselines
Checks run: targeted eval rerun, metric snapshot comparison, script smoke test
Passed: yes
Not validated: full benchmark suite
Follow-up risk: long-tail datasets still need a scheduled rerun
```

## Benchmark Or Eval Triggers

Use explicit benchmarks or evals when:

- output quality matters more than strict correctness
- model behavior or agent behavior is part of the feature
- the same task will be repeated often
- you need A/B comparison across prompts, models, or skill versions
