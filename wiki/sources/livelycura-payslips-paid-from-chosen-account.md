---
type: source
status: active
created: 2026-12-25
updated: 2026-12-25
tags: [livelycura, payroll, hrm, accounting, decision]
sources:
  - ../../raw/sources/2026-12-25-livelycura-payslips-paid-from-chosen-account.md
source_date: 2026-12-25
ingested: 2026-12-25
confidence: high
---

# LivelyCura: Payslips Are Paid From An Account Someone Chooses

## Source

- Raw file: [Payslips are paid from an account someone chooses](../../raw/sources/2026-12-25-livelycura-payslips-paid-from-chosen-account.md)
- Date: 2026-12-25
- Author: Product owner (verbatim)
- Ingested: 2026-12-25

## Core Claims

- Whoever pays generated payslips selects the account the money comes from.
- The default account (the Payroll payment account setting in accounting Configuration) is not used to pay payslips any more.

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

- Does "Each person's usual account" stay as a choice people can pick, or is it always one account picked by hand?
- Do Pay deductions and Give salary advance, which also start on the default, start empty too?
