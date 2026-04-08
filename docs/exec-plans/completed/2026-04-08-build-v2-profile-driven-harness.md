# Build V2 Profile-Driven Harness

## Request
Create a new project under `workspace/project/` for a reusable Harness bootstrap skill, remove the MinT-specific coupling, and push the result to `git@github.com:lysrain21/Harness-build-skill.git` on branch `v2`.

## Plan
### Step 1
Read the Pi skill docs and inspect the target repository.

### Step 2
Define the v2 shape: generic Harness logic plus a project profile input.

### Step 3
Write the new repo-level docs, the profile template, the new skill package, and the template assets.

### Step 4
Validate the scaffold, commit, and push branch `v2`.

## Options Considered
### Option 1
Only add another prompt file to the existing bootstrap.

### Option 2
Build a clearer v2 layer around a profile template, a reusable skill, and a deterministic scaffold script.

## Key Shapes
```text
project profile
  -> reusable skill
  -> stable scaffold
  -> generated harness docs
```

## Inner State / Why It Works
Option 2 is stronger because the older repo already had good Harness ideas, but they were still too close to one concrete project. The profile-driven split makes the reusable part visible and gives the next team a concrete input document instead of a vague instruction to rewrite everything manually.

## Progress
### Update 1
Read the Pi skill format docs and inspected the existing repository contents.

### Update 2
Created the new repo-level design, plan, generated, product-spec, and reference docs for v2.

### Update 3
Added the new `harness-from-profile/` skill package with references, scaffold script, and monorepo template assets.

### Update 4
Validated the scaffold script, committed the repo changes as `Add v2 profile-driven harness skill`, and pushed branch `v2` to `origin`.

## Result
The repo now has a first v2 implementation of a reusable Harness builder based on a project profile document, and the branch is published at `origin/v2`.