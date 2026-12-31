---
type: source
status: active
created: 2026-12-12
updated: 2026-12-31
tags: [bora-capital, backend, admin-portal, staff, permissions, auth]
sources:
  - ../../raw/sources/2026-12-12-bora-staff-records-and-invites.md
  - ../../raw/sources/2026-12-31-bora-no-access-sign-in-answer.md
source_date: 2026-12-12
ingested: 2026-12-12
confidence: high
---

# Bora Staff Records And Invites

## Source

- Raw file: [Staff access moves to staff records](../../raw/sources/2026-12-12-bora-staff-records-and-invites.md)
- Date: 2026-12-12
- Author: Owner instruction and agent repository change
- Ingested: 2026-12-12

## Core Claims

- **Admin access lives on a `staff` record per user** (owner, 2026-12-12): roles, direct permissions, invitation status, `passwordSetupRequired`, `invitedBy`.
- **The password stays on the user.** It is one password for the Bora app and the admin portal.
- **Inviting someone who already has a Bora account never asks for a password.** They get access at once and an email with the portal sign-in link. Only someone without an account, or whose account password was never chosen, gets the setup link and code.
- **Email and phone stay on the user,** read through `userId`. This differs from livelycura's Employee, which copies them: Bora app users can change their phone. Names moved to the staff record the same day; see [[wiki/sources/bora-staff-names|Bora Staff Names]].
- **`StaffUser.id` remains the user id.**
- **Sign-in says when access is missing** (owner, 2026-12-31): a right password for an app the account cannot use gets `FORBIDDEN` "You do not have access to <app name>.", and both staff apps say that the password is correct. Only a wrong password or an unknown number gets "Invalid credentials". Never merge the two answers again; `48f5973` had done that ([raw evidence](../../raw/sources/2026-12-31-bora-no-access-sign-in-answer.md)).

## Useful Details

- **Statuses:** `PENDING` (setup code outstanding), `ACCEPTED` (can sign in to staff apps), `REVOKED`.
- **Readers of the staff record:** staff-app sign-in, permissions, support assignee checks, and `me`'s roles and old `role`. They read only the staff record; a leftover `ADMIN` channel on a user grants nothing.
- **Migration `MOVE_STAFF_ACCESS_TO_STAFF_RECORDS_V1`** runs at startup and copies the old user fields. A pending invite to an existing customer becomes ACCEPTED. The old fields stay on users, unread.
- **The collection is named `staff` explicitly;** Mongoose would pluralize it to `staffs`.
- **Accounts the invite creates** still get no customer access, `accessChannels: []`, as before.

## Connections

- Project: `wiki/projects/bora-capital-backend.md`.
- Related: [[wiki/sources/bora-kyc-queue-and-customer-360|Bora KYC Queue And Customer 360]] (the previous staff-facing change).

## Contradictions Or Tensions

- Earlier staff design kept admin access on `users.accessChannels` and `platformRoles`; that is superseded.
- Backend `48f5973` (2026-12-30) answered missing access like a wrong password, to hide that a password was right. The owner reversed that on 2026-12-31, before it reached production.
- This record first said names stay on the user; superseded on 2026-12-12 by [[wiki/sources/bora-staff-names|Bora Staff Names]], because account names must match KYC.

## Open Questions

- Should a staff-only account made by an invite also get Bora app (customer) access, so the staff member can use the app with the same login?
- When should the unread old fields (`platformRoles`, `permissions`, `staffInvitationStatus`, the `ADMIN` channel) be removed from users?
