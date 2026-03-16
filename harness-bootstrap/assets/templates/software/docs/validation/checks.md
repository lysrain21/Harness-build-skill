# Validation Checks

This directory defines how to prove a change is correct.

## Minimum Validation Policy

Pick the smallest set of checks that can prove the task is done.

## Default Checks

- Run targeted unit tests for changed logic.
- Run integration or end-to-end checks when boundaries changed.
- Run lint or type checks for edited packages.
- Manually verify the changed user flow when UI behavior changed.
- Check logs, metrics, or runtime health when behavior depends on long-running services.

## Validation Template

For each task, capture:

- What was changed
- Which checks ran
- Which checks passed
- What was not validated
- Any follow-up risk

## Example Validation Note

```text
Changed: form submission error handling in apps/web
Checks run: unit tests for submit flow, typecheck for apps/web, API smoke check
Passed: yes
Not validated: mobile layout
Follow-up risk: retry behavior under slow network still untested
```

## Benchmark Or Eval Triggers

Use explicit benchmarks or evals when:

- output quality matters more than strict correctness
- model behavior or agent behavior is part of the feature
- the same task will be repeated often
- you need A/B comparison across prompts, models, or skill versions
