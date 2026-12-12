# Bora: staff access moves to staff records; inviting someone with a Bora account keeps their password

Date: 2026-12-12
Source: owner instruction in a Claude Code session, with uncommitted repository changes in `bora-capital-backend` (`feature/updates`) and `bora-admin-portal` (`develop`). Not committed as of this record.

## The owner's words (verbatim)

> there is one we did wrong at the staff invitation logic and we have to rework it. so sending staff invite can be sent to staff who already have an account for the app and making them enter a new password before login would cause trouble because the password would be use if the staff want to login to the bora app.
>
> we going to have a model called staff now that saves their staff info right, but the password stays at the use model.
>
> if it's a staff with account already, save the staff info in the staff model and send them the link to user info to login, and if they don't have an account create a user and staff and let them enter their verify and enter their password like it is now. check livelycura employee feature as reference

## What was wrong

- Admin access lived on the user: `accessChannels: ADMIN`, `platformRoles`, `permissions`, `staffInvitationStatus`.
- Every invite emailed a setup code. Completing it set a new password on the account, so inviting an existing Bora app customer replaced the password they use in the app.

## Built (uncommitted)

- **`staff` collection** (`StaffModel`), one record per user (`userId` unique). It holds `platformRoles`, `permissions`, `invitationStatus` (PENDING / ACCEPTED / REVOKED), `invitationAcceptedAt`, `passwordSetupRequired` and `invitedBy`.
- **The user keeps** the password, the names, the email and the phone number. Livelycura's Employee copies contact details; Bora reads them from the user instead, because app users can change their phone number and names, so a copy would go stale.
- **Invite with an existing account:**
  - access is ACCEPTED at once;
  - an email gives the portal's `/sign-in` link and says to use the Bora app phone number and password;
  - no code is sent, and the password is never touched.
- **Invite without an account:** a user and a PENDING staff record are created, and the setup link and code are emailed, as before. Completing setup sets the password and accepts the record.
- **Setup is also required** for an account an earlier invitation made and nobody finished, and for an onboarding account whose password was never chosen.
- **Readers of admin access now use the staff record:** permissions, staff-app sign-in (admin portal and Ghana Card app), support assignee checks, the `me` roles and the old `role` field.
- **`StaffUser.id` is still the user id,** so support assignees and audit actors keep matching.
- **`StaffInvitationResult`** gains `passwordSetupRequired`. `otpRequestId` and `expiresAt` are null when no setup is needed.
- **Startup migration `MOVE_STAFF_ACCESS_TO_STAFF_RECORDS_V1`** copies each user's admin access into a staff record. It is idempotent, and the old user fields are left unread so a rollback still works.
  - A pending invite to someone who already had a customer account becomes ACCEPTED.
  - A pending invite that made the account stays PENDING and still needs a password.
- **The portal's invite page** says "Admin access given" for an existing account and "Invitation sent" for a new one.

## Checks run

- **Backend:** full jest suite (238 suites, 2,339 tests) and `tsc` passed. The new and updated specs then passed. After the collection-name fix only that spec was re-run: 13 tests.
- **Portal:** `npm run validate` passed, with 60 files and 744 tests.
- **Live:** the isolated harness seeded staff in the old shape and ran the real migration. 35 of 35 checks passed:
  - an existing customer was invited, signed in to the portal with their app password, and still signed in to the app;
  - their password hash was unchanged;
  - a new person was invited, completed setup and signed in;
  - disable and re-invite worked;
  - the migration's second run did nothing.
- **Found live:** Mongoose pluralized the `staff` model to a `staffs` collection, so the collection name is now passed explicitly.
