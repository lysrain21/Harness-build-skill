# Monorepo Map

Fill this file with the real research layout for `__PROJECT_NAME__`. Keep it short and factual.

## Top-Level Layout

```text
datasets/
experiments/
analysis/
reports/
scripts/
docs/
plans/
```

## Inventory Template

| Path | Owner | Purpose | Allowed Dependencies | Notes |
| --- | --- | --- | --- | --- |
| `datasets/raw` | TODO | Source datasets or pointers to immutable raw data | external sources only | replace or delete if not present |
| `datasets/processed` | TODO | Derived datasets prepared for analysis | `datasets/raw`, `scripts` | document refresh policy |
| `experiments/baselines` | TODO | Runnable experiment definitions | `datasets/processed`, `scripts` | rename to real experiment areas |
| `analysis/` | TODO | Notebooks or scripts for result inspection | `datasets/processed`, `experiments` | keep outputs reproducible |
| `reports/` | TODO | Durable summaries, papers, or dashboards | `analysis`, `experiments` | link back to source artifacts |
| `scripts/` | TODO | Automation and evaluation entrypoints | low-level tooling only | document main commands |

## How To Use This File

Use this file before:

- moving code across packages
- creating a new experiment or dataset layer
- introducing a new dependency edge
- deciding where a fix should live

## Maintenance Rule

Update this file whenever package ownership or boundaries change.
