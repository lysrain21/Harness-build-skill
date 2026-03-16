# Architecture Index

This directory explains what `__PROJECT_NAME__` studies, where each dataset or experiment change belongs, and which reproducibility boundaries must stay stable.

## Read Order

1. Read this file.
2. Read `docs/architecture/monorepo-map.md`.
3. Read any experiment- or domain-specific architecture file that matches the task.

## Core Questions This Directory Answers

- Which dataset, experiment, or analysis area owns the change?
- Which artifacts are source material versus derived outputs?
- Which configs, metrics, or schemas must remain reproducible?
- Which steps belong in automation versus notebooks or reports?

## Minimum Architectural Model

Use a simple model first and refine later.

- `datasets/` contains raw and processed data definitions.
- `experiments/` contains runnable experiment configs and execution logic.
- `analysis/` contains notebooks, scripts, or derived analytical workflows.
- `reports/` contains durable outputs intended for review or sharing.
- `scripts/` contains repeatable automation, helpers, and evaluation entrypoints.
- `docs/` contains durable repository knowledge.

## Boundary Rules

- Raw data definitions stay clearly separated from derived data products.
- Experiment configs should be versioned and discoverable.
- Analysis should not silently mutate source datasets.
- Reports should point back to the experiments or inputs they summarize.
- Reusable automation belongs in `scripts/`, not only in notebooks.

## How To Extend This Directory

Add one short file per important domain or layer.

Good examples:

- `dataset-provenance.md`
- `eval-metrics.md`
- `experiment-lifecycle.md`
- `reporting.md`
- `tooling.md`

Keep each file focused on ownership, boundaries, and decisions.
