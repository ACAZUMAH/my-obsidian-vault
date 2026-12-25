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

- Built on 2026-12-25 on `feature/hrm` in the backend, web app, serlp-mobile and SERLP Team, not yet in `develop`. Paid from starts empty and is required, with no default even when there is only one account.
- `develop` still asks only for the payment date and pays from the default.

## Connections

- [[../projects/livelycura-backend|LivelyCura Backend]]
- [[../projects/livelycura-pharmacy-portal|LivelyCura Pharmacy Portal]]
- [[../projects/serlp-mobile|SERLP Mobile]]
- [[livelycura-develop-accounting-is-the-standard|Develop's Accounting Is The Standard For Payroll]]

## Contradictions Or Tensions

- The Payroll payment account setting comes from develop's live accounting, where payroll payments need it. Payments recorded before each one kept its own account still book from it, so the stored setting has to stay readable.

## Open Questions

- None. The plan the owner approved with "Start building" on 2026-12-25 also covers Pay deductions and Give salary advance, which start empty too, and takes the Payroll payment account box off the Configuration screens.
