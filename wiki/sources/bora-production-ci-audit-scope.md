---
type: source
status: active
created: 2026-09-18
updated: 2026-12-09
tags: [bora-capital, ci, dependencies]
sources:
  - ../../raw/sources/2026-09-18-bora-production-ci-audit-scope.md
  - ../../raw/sources/2026-12-09-bora-mongoose-9-upgrade-for-production-audit.md
---

# Bora Production CI Audit Scope

## Source

- Raw file: [Direct user instruction](../../raw/sources/2026-09-18-bora-production-ci-audit-scope.md)
- Raw file: [Mongoose 9 upgrade for the production audit](../../raw/sources/2026-12-09-bora-mongoose-9-upgrade-for-production-audit.md) (user decision, 2026-12-09)
- Date: 2026-09-18
- Author: User
- Ingested: 2026-09-18

## Core Claims

- Run `yarn audit:production` only in the production CI workflow, not the reusable workflow shared by PR and staging CI.
- Clear high and critical advisories by upgrading; `security/audit-exceptions.json` stays empty. When the fix needs a major upgrade, the user chose the upgrade (Mongoose 8 to 9 for the critical `mongodb` SRV advisory, 2026-12-09) over a dated exception.

## Useful Details

- Production deployment remains gated by both the reusable build/test job and a production-owned dependency audit job.
- This changes CI placement; it does not remove the audit script or change local package scripts.

## Connections

- [[../projects/bora-capital-backend|Bora Capital Backend]]

## Contradictions Or Tensions

- Supersedes the earlier placement of the production dependency audit in the shared reusable workflow.

## Open Questions

- None for the requested workflow scope.
