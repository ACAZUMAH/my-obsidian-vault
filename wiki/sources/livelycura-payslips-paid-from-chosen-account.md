---
type: source
status: active
created: 2026-12-25
updated: 2026-12-25
tags: [livelycura, payroll, hrm, accounting, decision]
sources:
  - ../../raw/sources/2026-12-25-livelycura-payslips-paid-from-chosen-account.md
  - ../../raw/sources/2026-12-25-livelycura-payslips-always-one-account.md
source_date: 2026-12-25
ingested: 2026-12-25
confidence: high
---

# LivelyCura: Payslips Are Paid From An Account Someone Chooses

## Source

- Raw file: [Payslips are paid from an account someone chooses](../../raw/sources/2026-12-25-livelycura-payslips-paid-from-chosen-account.md)
- Raw file: [Payslips are always paid from one account](../../raw/sources/2026-12-25-livelycura-payslips-always-one-account.md)
- Date: 2026-12-25
- Author: Product owner (verbatim)
- Ingested: 2026-12-25

## Core Claims

- Whoever pays generated payslips selects the account the money comes from.
- The default account (the Payroll payment account setting in accounting Configuration) is not used to pay payslips any more.
- Each Mark as paid press pays everyone ticked from one account, picked by hand. "Each person's usual account" is not a choice; a group paid in different ways takes one press per account.
- This replaces the earlier payroll design, where each employee had a "Usually paid from" account.

## Useful Details

- State on 2026-12-25, `feature/hrm` (not yet in `develop`): the Paid from box exists in Mark as paid on the web and on serlp-mobile, but it opens on "Each person's usual account", and anyone with no usual account falls back to the default. The change is not built yet.
- `develop` still asks only for the payment date and pays from the default.

## Connections

- [[../projects/livelycura-backend|LivelyCura Backend]]
- [[../projects/livelycura-pharmacy-portal|LivelyCura Pharmacy Portal]]
- [[../projects/serlp-mobile|SERLP Mobile]]
- [[livelycura-develop-accounting-is-the-standard|Develop's Accounting Is The Standard For Payroll]]

## Contradictions Or Tensions

- The Payroll payment account setting comes from develop's live accounting, where payroll payments need it. Payments recorded before each one kept its own account still book from it, so the stored setting has to stay readable.

## Open Questions

- Proposed in the build plan, not yet approved: Pay deductions and Give salary advance start empty too, and the Payroll payment account box leaves the Configuration screens.
