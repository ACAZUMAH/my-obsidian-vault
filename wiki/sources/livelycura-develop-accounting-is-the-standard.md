---
type: source
status: active
created: 2026-12-16
updated: 2026-12-16
tags: [livelycura, accounting, payroll, hrm, decision]
sources:
  - ../../raw/sources/2026-12-16-livelycura-develop-accounting-is-the-standard.md
source_date: 2026-12-16
ingested: 2026-12-16
confidence: high
---

# LivelyCura: Develop's Accounting Is The Standard For Payroll

## Source

- Raw file: [Develop's accounting is the standard](../../raw/sources/2026-12-16-livelycura-develop-accounting-is-the-standard.md)
- Date: 2026-12-16
- Author: Product owner (verbatim)
- Ingested: 2026-12-16

## Core Claims

- What `develop` carries from the accounting work (merged from `feature/accounting` from about 8 Dec 2026) is what is live: the system accounts plan, defer-never-block postings, Pending entries, real amounts, payments recording their accounts, and reconciliation warnings.
- Payroll and other feature-branch work follow those rules, conventions and screens.
- When merging `develop`, accounting conflicts adopt develop's rule rather than keeping the feature branch's version.
- Agents fix every gap in the same run and leave no follow-ups for the owner.

## Useful Details

- The closing remark is a standing instruction: no follow-ups are left for the owner.

## Connections

- [[../projects/livelycura-backend|LivelyCura Backend]]
- [[../projects/livelycura-pharmacy-portal|LivelyCura Pharmacy Portal]]

## Contradictions Or Tensions

- None recorded.

## Open Questions

- Which payroll postings still differ from develop's accounting rules is for the build to find and fix in the same run.
