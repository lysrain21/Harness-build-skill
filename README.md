# Harness Bootstrap

Harness Bootstrap is a best-practical scaffold for building an agent-first Harness system. It packages the core ideas from OpenAI's February 11, 2026 "Harness engineering" article into a reusable skill plus three ready-to-copy repository templates.

This repo is designed for teams who want agents to work from repository truth instead of chat memory. The result is a fast starting point for software engineering, research workflows, and general operational or knowledge-work systems.

## Why This Exists

Most teams do not need a giant agent manual. They need a small, legible operating system:

- `AGENTS.md` as a map, not an encyclopedia
- versioned docs as the system of record
- explicit invariants and validation
- active plans and debt tracking in-repo
- cleanup loops that keep agent output from drifting

That is what this scaffold gives you.

## What You Get

- `harness-bootstrap/`: the reusable skill package
- `harness-bootstrap/scripts/bootstrap_harness.py`: a deterministic scaffold copier
- `harness-bootstrap/assets/templates/software`: a code-focused Harness template
- `harness-bootstrap/assets/templates/research`: a research and eval Harness template
- `harness-bootstrap/assets/templates/general`: a mixed workflow Harness template
- `agent-harness-minimal/`: the original minimal source material kept as reference

## Quick Start

Install or copy the `harness-bootstrap/` folder into your Codex skills directory, then invoke it directly:

```text
Use $harness-bootstrap to scaffold an agent-first Harness for this repository.
```

You can also bootstrap without the skill runtime:

```bash
python3 harness-bootstrap/scripts/bootstrap_harness.py \
  --template software \
  --target /path/to/your-repo \
  --project-name my-product
```

After scaffolding:

1. Rewrite `AGENTS.md` so it points at the real repo docs.
2. Fill `docs/architecture/monorepo-map.md` with actual ownership and boundaries.
3. Replace the validation placeholders with real commands.
4. Add the first task plan under `plans/active/` for non-trivial work.

## Template Guide

### `software`

Use this when the repository primarily owns product code, services, packages, or infrastructure.

### `research`

Use this when the repository primarily owns datasets, experiments, analyses, or benchmark/eval outputs.

### `general`

Use this when the repository primarily owns workflows, references, deliverables, or automations that are not centered on a traditional codebase.

## Design Principles

The scaffold follows a few strong rules:

- keep repository knowledge local and versioned
- prefer progressive disclosure over one giant instruction file
- enforce boundaries and invariants mechanically when they repeat
- treat validation and cleanup as first-class parts of the system
- optimize for agent legibility, not just human intuition

## Repo Layout

```text
.
├── harness-bootstrap/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── scripts/bootstrap_harness.py
│   ├── references/
│   └── assets/templates/
├── agent-harness-minimal/
└── task.md
```

## Positioning

This project is intended to be the best practical Harness system bootstrap for teams using Codex-style agents today: small enough to adopt quickly, opinionated enough to keep agents effective, and flexible enough to adapt to software, research, or general work.
