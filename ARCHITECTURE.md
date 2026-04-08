# Architecture

## Overview

This repo now has two layers:

```text
Layer 1: legacy reference material
  - harness-bootstrap/
  - agent-harness-minimal/
  - OpenAI source PDF

Layer 2: profile-driven Harness builder
  - harness-from-profile/
  - repo-level design docs
  - repo-level profile template
  - repo-level plan tracking
```

The first layer shows earlier concrete bootstrap work.
The second layer abstracts that work into a reusable system that can be pointed at other monorepos.

## Main Components

### `harness-from-profile/`
The new reusable skill package.
It contains the skill prompt, helper references, a deterministic scaffold script, and the base monorepo template.

### `docs/generated/harness-profile-template.md`
The canonical input document a human fills in before the bootstrap begins.
This is the project-specific fact layer.

### `docs/design-docs/`
The design reasoning for why this abstraction exists and how the generated Harness should behave.

### `docs/product-specs/`
Concrete product docs for the deliverables in this repo, especially the `harness-from-profile` skill itself.

### `docs/exec-plans/`
The active/completed execution record for this repo.

## Translation Model

The intended translation flow is:

```text
human project knowledge
  -> HARNESS_PROFILE.md
  -> harness-from-profile skill
  -> generated repo docs and skeleton
```

The profile captures the facts.
The skill provides the operating logic.
The scaffold script provides the deterministic file skeleton.

## Boundary

- The profile should carry project facts.
- The skill should carry reusable workflow logic.
- The template assets should carry stable file roles.
- The generated target repo should carry the final project truth.

If those boundaries blur, the Harness becomes harder to reuse.
