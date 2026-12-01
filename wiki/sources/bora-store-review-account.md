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

## Build (2026-12-01, committed `a607d70` and pushed on `feature/updates`)

- `src/services/auth/reviewAccount.ts` holds the phone and code constants, `isReviewAccountCode` (exact stored phone and a covered purpose) and `reviewAccountCodeReservation` (no wait, nothing recorded).
- `createAuth` and `replaceAuthCode` take an optional `phoneNumber`, issue the fixed code only when `isReviewAccountCode` holds, write `REVIEW_ACCOUNT_CODE_ISSUED` (actor, `otpPurpose`), and return `isReviewCode`. A caller that passes no phone number gets a random code.
- `signin`, `register`, `sendForgetPasswordOtp`, `authExistingCustomer` and `resendOtp` pass the account's phone, skip `reserveAuthRequest` for the review account, and send nothing when `isReviewCode` is true. `requestWithdrawal`, `createMobileMoneyWallet` and staff invites are unchanged.
- Verification: `reviewAccountCode.spec.ts` (real issue and check against sift-matched in-memory records, including another phone sending the fixed code being refused) and `reviewAccountDelivery.spec.ts` (nothing sent, no cooldown, withdrawal resend still random and sent), 19 tests; six mutation checks all caught. Full suite: 221 of 222 suites and all 2,121 tests passed; the one suite that failed to load, `tests/unit/app.spec.ts`, mocks `src/config/env`, which a separate uncommitted change in the same checkout moved. Build and repo-wide Prettier passed.
- Committed as `a607d70` and pushed to `feature/updates` at the owner's instruction (pre-commit hook: 222 suites, 2,124 tests). The owner's own config move to `src/common/config/env.ts` stays uncommitted; the agent repointed the `tests/unit/app.spec.ts` mock it had missed. No deploy yet.

## Connections

- [[../projects/bora-capital-backend|Bora Capital Backend]]
- [[../projects/livelycura-backend|LivelyCura Backend]]

## Contradictions Or Tensions

- None.

## Open Questions

- None.
