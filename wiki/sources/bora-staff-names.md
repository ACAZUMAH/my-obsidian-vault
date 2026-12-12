---
type: source
status: active
created: 2026-12-12
updated: 2026-12-12
tags: [bora-capital, backend, admin-portal, staff, kyc]
sources:
  - ../../raw/sources/2026-12-12-bora-staff-names.md
source_date: 2026-12-12
ingested: 2026-12-12
confidence: high
---

# Bora Staff Names

## Source

- Raw file: [Staff names are kept apart from account names](../../raw/sources/2026-12-12-bora-staff-names.md)
- Date: 2026-12-12
- Author: Owner instruction and agent repository change
- Ingested: 2026-12-12

## Core Claims

- **Staff names live on the staff record** (owner, 2026-12-12). A user account's `firstName`/`lastName` must match the customer's KYC with BCL, so staff may go by a different name.
- **Only the email and phone number are shared** between the account and the staff record.
- **Invites never change an existing account's names,** except to fill in names an unfinished onboarding account lacks.
- **Administrators rename staff with `updateStaffName`** (`staff.update`); staff cannot rename themselves.
- **Clients read `User.staffName`, never `User.firstName`, for a staff member.** `User.firstName` is not overloaded, because Apollo caches every `User` by id.

## Useful Details

- `User.staffName` is nullable: null for someone who was never staff, or whose staff name is blank.
- An account opened by an unfinished "Link your account" can have no names, and `User.firstName` is `String!`; selecting it for such an account fails the whole query. Staff screens select `staffName` only.
- Staff search matches staff names, account email and phone, not account names.
- Startup migration `COPY_STAFF_NAMES_FROM_USERS_V1` runs after `MOVE_STAFF_ACCESS_TO_STAFF_RECORDS_V1` and copies the account names once.
- The sign-in code email still greets by the account name: the code is for the shared account.
- Customer app change (support chat shows the agent's `staffName.firstName`) is in `docs/frontend-handoff-2026-12-12-staff-names.md`.

## Connections

- Project: `wiki/projects/bora-capital-backend.md`.
- Builds on: [[wiki/sources/bora-staff-records-and-invites|Bora Staff Records And Invites]].

## Contradictions Or Tensions

- Supersedes the staff-records claim that names stay on the user and are read through `userId`.
- `updateUser` lets any signed-in user change their own names, which conflicts with account names matching KYC.

## Open Questions

- Should `updateUser` stop letting users change their own first and last names?
