# Validation Checks

This directory defines how to prove a change is correct.

## Minimum Validation Policy

Pick the smallest set of checks that can prove the task is done.

## Default Checks

- Run the changed automation or checklist on one representative task.
- Manually verify the changed deliverable against its source references.
- Run lint, type, or syntax checks for edited scripts when applicable.
- Confirm that approvals, handoffs, or publishing steps still make sense after the change.
- Capture anything intentionally left unvalidated.

## Validation Template

For each task, capture:

- What was changed
- Which checks ran
- Which checks passed
- What was not validated
- Any follow-up risk

## Example Validation Note

```text
Changed: proposal delivery checklist in workflows/production
Checks run: checklist walkthrough, template smoke test, automation syntax check
Passed: yes
Not validated: full reviewer handoff in production
Follow-up risk: one approval path is still manual and undocumented
```

## Benchmark Or Eval Triggers

Use explicit benchmarks or evals when:

- output quality matters more than strict correctness
- model behavior or agent behavior is part of the feature
- the same task will be repeated often
- you need A/B comparison across prompts, models, or skill versions
