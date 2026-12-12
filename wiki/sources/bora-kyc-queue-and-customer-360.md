---
type: source
status: active
created: 2026-12-11
updated: 2026-12-11
tags: [bora-capital, backend, admin-portal, kyc, customers, permissions]
sources:
  - ../../raw/sources/2026-12-11-bora-kyc-queue-and-customer-360-apis.md
source_date: 2026-12-11
ingested: 2026-12-11
confidence: high
---

# Bora KYC Queue And Customer 360

## Source

- Raw file: [KYC queue and Customers APIs built](../../raw/sources/2026-12-11-bora-kyc-queue-and-customer-360-apis.md)
- Date: 2026-12-11
- Author: Owner instruction and agent repository change
- Ingested: 2026-12-11

## Core Claims

- **Staff customer access** uses three new permissions:
  - `customers.read`: the directory and Customer 360;
  - `kyc.read`: the KYC queue, saved form and selfie checks;
  - `kyc.check`: ask BCL for its decision.
- **BCL makes every KYC decision.** Bora derives a KYC stage from what it recorded: `NOT_SUBMITTED`, `RETURNED`, `AWAITING_BCL`, `NEEDS_ATTENTION`, `REJECTED`, `APPROVED`. Any linked BCL identity counts as `APPROVED`.
- **The admin portal's Finance operations page was removed** (owner, 2026-12-11). The backend's B10 staff transactions and reconciliation APIs remain, but have no portal screen.
- **Customer 360 reuses the B10 lists** for a customer's deposits and withdrawals, and the support queue for their cases, through a new `customerId` filter.
- **Staff never see** KYC document images, full wallet or card numbers, or audit metadata.

## Useful Details

- **Stored text:** a BCL-linked investor's `dateOfBirth` and `gender` are BCL's own text, for example `1970-01-01T00:00:00` and `FEMALE`. Staff types expose them as `String`.
- **Customer activity:** the customer-actor side is limited to customer app event types, so a staff member who is also a customer does not see their staff work listed as customer activity.
- **KYC detail page:** queue rows open `/kyc/:customerId`, which needs only `kyc.read`. Customer 360 is offered when `customers.read` is held.
- **Grow Wealth:** a BCL failure on Grow Wealth no longer hides the fund accounts; the response marks Grow Wealth unavailable.

## Connections

- Project: `wiki/projects/bora-capital-backend.md`.
- Related: [[wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog|Bora Deposit And Withdrawal Flow Decisions And Fix Backlog]] (B10 reconciliation APIs).

## Contradictions Or Tensions

- The 2026-11-21 decision that staff reconcile deposits in the admin portal (B10) now has no portal screen, because the owner removed Finance operations.

## Open Questions

- Should the B10 reconciliation actions (complete at BCL, send again, mark refunded) get a home again, for example on Customer 360's Transactions tab?
