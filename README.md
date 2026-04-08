# Harness Build Skill

Harness Build Skill is a profile-driven bootstrap project for building agent-first monorepo Harness systems.

The core idea is simple:

1. fill one project profile document
2. let a reusable skill read that profile
3. scaffold a legible Harness structure around the real project facts

This keeps the generic Harness operating model separate from project-specific policy.

## What V2 Adds

This branch adds a new reusable layer on top of the earlier bootstrap work:

- `harness-from-profile/` - a skill that reads a project profile and builds the Harness around it
- `docs/generated/harness-profile-template.md` - the profile document a team fills in first
- `docs/design-docs/` - the design logic behind the abstraction
- `docs/exec-plans/` - active/completed work tracking for this repo itself
- repo-level docs that dogfood the same Harness shape being generated for other projects

## Core Shape

```text
generic harness
  <- folder structure
  <- doc roles
  <- planning system
  <- archive rules

project profile
  <- project purpose
  <- repo map
  <- routing rules
  <- workflows
  <- quality priorities

skill
  <- reads profile
  <- scaffolds harness
  <- fills stable docs
  <- leaves TODOs where facts are missing
```

## Quick Start

### 1. Fill a profile

Start from `docs/generated/harness-profile-template.md` and create a real `HARNESS_PROFILE.md` for your target repo.

### 2. Use the skill

Install or copy `harness-from-profile/` into your Pi skills directory, then invoke it for the target repo.

```text
Use $harness-from-profile to bootstrap this monorepo from HARNESS_PROFILE.md.
```

### 3. Or run the scaffold script directly

```bash
python3 harness-from-profile/scripts/bootstrap_harness_scaffold.py \
  --template monorepo \
  --target /path/to/target-repo \
  --project-name my-project
```

The script creates the stable skeleton. The skill is responsible for translating the real profile into repo-specific docs.

## Repo Layout

```text
.
├── AGENTS.md
├── ARCHITECTURE.md
├── DESIGN.md
├── FRONTEND.md
├── PLANS.md
├── PRODUCT_SENSE.md
├── QUALITY_SCORE.md
├── RELIABILITY.md
├── SECURITY.md
├── docs/
│   ├── design-docs/
│   ├── exec-plans/
│   ├── generated/
│   ├── product-specs/
│   └── references/
├── harness-from-profile/
│   ├── SKILL.md
│   ├── scripts/
│   ├── references/
│   └── assets/templates/monorepo/
├── harness-bootstrap/            # earlier v1 bootstrap work kept as reference
└── agent-harness-minimal/        # earlier minimal source material kept as reference
```

## Legacy Material

This repo already had a useful first-generation bootstrap:

- `harness-bootstrap/`
- `agent-harness-minimal/`
- `Harness engineering_ leveraging Codex in an agent-first world _ OpenAI.pdf`

V2 does not delete that history. It builds a more abstract, profile-driven layer next to it.

## Why This Matters

A good Harness should not be hard-coded to one product. It should separate:

- the reusable operating system
- the project-specific facts

That separation is what this repo is trying to make practical.
