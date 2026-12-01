---
type: source
status: active
created: 2026-12-01
updated: 2026-12-01
tags: [bora-capital, auth, app-store, testing]
sources:
  - ../../raw/sources/2026-12-01-bora-store-review-account-fixed-code-decision.md
---

# Bora Store Review Account

## Source

- Raw file: [Owner decisions](../../raw/sources/2026-12-01-bora-store-review-account-fixed-code-decision.md)
- Date: 2026-12-01
- Author: User (owner)
- Ingested: 2026-12-01

## Core Claims

- One App Store / Play Store review account, matched by its exact stored `+233` phone number, gets one fixed code for signup, sign-in, forgot-password and existing-customer codes, including resends.
- The phone number and code are constants in the backend source, as in LivelyCura's `checkTestUser`; the owner rejected environment variables for them.
- Withdrawal and Mobile Money wallet codes for the account stay random and are sent as usual.
- The account's fixed codes skip the code-send cooldown, because nothing is sent.
- The owner created the production account; no production script was needed.

## Useful Details

- The fixed code is issued through the normal challenge, so the 10-minute expiry, 5 attempts, single use and request/purpose/client binding still apply. This is stricter than LivelyCura, which skips the stored-code check at verification.
- No SMS or email is sent for a fixed code, and each fixed code issued writes a security audit event.
- The account's phone number, email address, code and password are never recorded in the vault, which is public.

## Connections

- [[../projects/bora-capital-backend|Bora Capital Backend]]
- [[../projects/livelycura-backend|LivelyCura Backend]]

## Contradictions Or Tensions

- None.

## Open Questions

- None.
