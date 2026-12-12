# Bora: staff names are kept apart from account names

Date: 2026-12-12
Source: owner instruction in a Claude Code session, with uncommitted repository changes in `bora-capital-backend` (`feature/updates`), `bora-admin-portal` (`develop`) and `bora-ghana-card-verification` (`main`). Not committed as of this record.

## The owner's words (verbatim)

> please the names, I am thinking right, staff can decide keep different names, how about that?, because the user account info must match that kyc from bcl. so the staff names should be different from user names
> is only the email and the phone number that must be kept on the user and stay the same

The owner approved the proposed design with "Go ahead".

## Design agreed

- The staff record gets its own `firstName` and `lastName`: the name the person goes by at Bora.
- A user account's `firstName` and `lastName` stay the account names, which must match the customer's KYC with BCL. Only the email and phone number are shared between the account and the staff record.
- An invite's names always go on the staff record. A new account also gets them. An existing account's names are not changed, except that an account with no names (an unfinished "Link your account" onboarding) gets its missing names filled from the invite.
- Administrators correct staff names with a new `updateStaffName` mutation (permission `staff.update`) and the name fields in the portal's edit dialog. Staff cannot edit their own staff name.
- New nullable field `User.staffName { firstName lastName }`; null for someone who was never staff or has a blank staff name. `User.firstName` is not overloaded, because Apollo caches every `User` by id and the two names would overwrite each other.
- Staff screens (admin portal, Ghana Card app) show the staff name. The customer app's support chat should show the agent's staff name; that is a handoff, not done here.
- Startup migration `COPY_STAFF_NAMES_FROM_USERS_V1` copies each staff member's current account names onto their staff record, once.

## Built (uncommitted)

- Backend: staff record names, `toStaffName` validation, invite/resend/sign-in emails greet by the staff name, staff search matches staff names plus account email and phone, `updateStaffName` with a `STAFF_NAME_UPDATED` audit, `User.staffName`, deposit reconciliation actor names from the staff record, the migration, and `docs/frontend-handoff-2026-12-12-staff-names.md` for the customer app.
- Admin portal: every staff name read uses `staffName`; the edit dialog renames and changes access, and reports a saved rename when the access change after it fails; fallbacks for an agent with no staff name.
- Ghana Card app: officer names and the signed-in session use `staffName`.

## Checks run

- Backend: full jest suite (239 suites, 2,362 tests), `tsc` and prettier passed.
- Admin portal: `npm run validate` passed.
- Ghana Card app: `npm run check` passed (9 files, 38 tests).
- Throwaway harness (isolated MongoDB, fake email and NIA, backend on port 8090): 31 of 31 live checks passed, including the migration, rename, KYC names left alone, the nameless onboarding invite, blank staff name returned as null, and support assignee and sender names for the portal and the customer app. A browser check of the portal's staff list and edit dialog against the harness passed.

## Open owner question

- `updateUser` lets any signed-in user change their own first and last names, which conflicts with "account names must match KYC".
