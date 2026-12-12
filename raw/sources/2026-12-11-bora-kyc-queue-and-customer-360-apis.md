# Bora: KYC queue and Customers APIs built, wired into the admin portal; Finance operations removed

Date: 2026-12-11
Source: owner instruction in a Claude Code session, with the repository changes in `bora-capital-backend` and `bora-admin-portal`. Committed and pushed at the owner's instruction ("Commit and push", 2026-12-12): backend `8d330d6` on `feature/updates`, portal `1a31b9b` on `develop`.

## The owner's words (verbatim)

> So the frontend dev added kys queue tab, customers tab and we need to add apis for them, so let's add them and configure it to the admin. remove the finance operation away, there is no need for that

## What was there

- The portal's KYC queue, Customers and Customer 360 pages were placeholders from 2026-10-07, all gated on `staff.read`. The backend had no staff customer or KYC query.
- The Finance operations page was also a placeholder: tabs for deposits, withdrawals and reconciliation, never wired.
- The backend's staff transactions and reconciliation APIs (B10) stay; only the portal page was removed. After this change, the B10 close actions have no portal screen.

## Built

**Permissions** (new namespaces; Administrator's `*` covers them):
- `customers.read`: the directory and Customer 360.
- `kyc.read`: the KYC queue, a customer's KYC stage, saved form and selfie checks.
- `kyc.check`: ask BCL for its decision on a form waiting for review.

**KYC stage**, derived from what Bora records:
- `NOT_SUBMITTED`
- `RETURNED`: refused by NIA or BCL before review; a form is saved
- `AWAITING_BCL`: `SUBMITTED` with a supervision ID
- `NEEDS_ATTENTION`: `SUBMITTED` with no supervision ID; BCL's answer was never saved
- `REJECTED`
- `APPROVED`: approved, or any linked BCL identity

BCL makes every KYC decision.

**Backend queries**
- `getCustomers`:
  - search by each name word, email, phone in any written form, or fund account number;
  - filters on KYC stage, access and sign-up dates;
  - customers only, so invited staff are excluded.
- Customer 360:
  - `getCustomer`, `getCustomerAccounts` (BCL through the customer cache; a Grow Wealth failure leaves the fund accounts and is marked unavailable);
  - `getCustomerGoals`, `getCustomerWallets` (last 4 digits only), `getCustomerBiometricDevices`;
  - `getCustomerActivity`: audit events by type and outcome only. It shows the customer's own app event types, plus events done to their account.
- A `customerId` filter on `getAdminDeposits`, `getAdminWithdrawals` and `getCustomerSupportCases`.
- `getKycQueue` (defaults to the four follow-up stages), `getKycQueueSummary`, `getCustomerKyc` (the form without images, BCL reference, selfie checks, and the customer).
- `checkCustomerKycWithBcl`: runs the existing `refreshKycApproval` for one customer and audits `KYC_STATUS_CHECKED`.
- Two user indexes: `{createdAt:-1}` and `{kycStatus:1, createdAt:-1}`.

**Admin portal**
- Finance operations removed. This also frees the `g f` shortcut for Funds.
- KYC queue: follow-up count tiles, stage filter, search. Rows open `/kyc/:customerId`, which needs only `kyc.read` and offers "Open Customer 360" when `customers.read` is held.
- Customers directory, and Customer 360 tabs: Profile, KYC, Accounts, Goals, Transactions, Wallets, Support, Security, Activity. Each tab is gated on its own permission and loads only when opened.
- The portal schema was re-synced from the backend. That pulled in the 2026-12-08 nullable fund benchmark (backend `a4765a9d`); the fund viewer now shows "None" and the editor opens such a fund with empty benchmark fields.

**Left out on purpose:** KYC document images, and staff revoking a customer's device.

## Review and fixes

An independent review (three lenses, a skeptic per lens) confirmed four of six findings. All four were fixed:
1. **High:** Customer 360 failed for BCL-linked investors. Their `dateOfBirth` and `gender` are stored as BCL's text (`1970-01-01T00:00:00`, `FEMALE`) and were typed `DateTime`/`Gender`. Both are now `String`.
2. **Medium:** a role with only `kyc.*` could not open queue rows. Fixed by the `/kyc/:customerId` page.
3. **Low:** the directory filtered on raw `kycStatus` while showing the derived stage. It now filters by stage.
4. **Low:** a staff member who is also a customer had their staff actions listed as customer activity. The customer-actor side is now limited to customer app event types.

Not accepted: `kyc.check` returning the KYC view without `kyc.read`. That matches the existing pattern where action permissions return the record they act on.

## Verification

- **Backend:** 233 suites, 2,291 tests; `tsc`, build and Prettier pass; 30 mutation checks caught.
- **Portal:** `npm run validate` passes (60 files, 743 tests, contract tests, security scan, build).
- **Live run:** the throwaway harness (`.verification-harness`, own MongoDB, fakes, backend on 8090, portal on 5184) with seeded customers in every stage, as an administrator and as a KYC-only officer.
- **Not checked live:** fund balances. The harness's fake BCL has no fund-accounts or Grow Wealth endpoints.
