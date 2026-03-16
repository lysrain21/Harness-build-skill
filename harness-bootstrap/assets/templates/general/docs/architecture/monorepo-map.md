# Monorepo Map

Fill this file with the real workflow layout for `__PROJECT_NAME__`. Keep it short and factual.

## Top-Level Layout

```text
workflows/
references/
deliverables/
automation/
docs/
plans/
```

## Inventory Template

| Path | Owner | Purpose | Allowed Dependencies | Notes |
| --- | --- | --- | --- | --- |
| `workflows/intake` | TODO | Initial intake and triage process | `references`, `automation` | rename to real workflows |
| `workflows/production` | TODO | Main delivery workflow | `references`, `deliverables`, `automation` | replace or delete if not present |
| `references/` | TODO | Canonical source material and rules | external sources only | document freshness expectations |
| `deliverables/templates` | TODO | Reusable output templates | `references` | optional |
| `automation/` | TODO | Scripts, prompts, and repeatable helpers | low-level tooling only | document entrypoints |
| `docs/` | TODO | Durable repo operating knowledge | none | add domain-specific docs over time |

## How To Use This File

Use this file before:

- moving code across packages
- creating a new workflow or automation layer
- introducing a new dependency edge
- deciding where a fix should live

## Maintenance Rule

Update this file whenever package ownership or boundaries change.
