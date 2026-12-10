# Wallet key accepts generator keys; staff can delete Ghana Card verifications

Date: 2026-12-10
Source: direct user statements in a `bora-capital-backend` Claude Code session (quoted), plus the agent's verification.

## Wallet credential key

Trigger: the Ghana Card helper was changed to accept the owner's alphanumeric generator keys, and the wallet helper's identical strict base64 check was left as an open risk. The user asked: "I thought you said the wallet encryption had the same issue so why did you leave it out", then: "how would there be existing data when it has been failing? fucking update it".

Built the same day in `src/security/walletCredentials.ts`:

- Any random secret of at least 32 characters on one line works, such as the owner's 256-bit alphanumeric generator keys. It is used as text for the HKDF input key material.
- A key that is the canonical base64 of exactly 32 bytes (44 characters ending in `=`) is still decoded, so ciphertexts written under an `openssl rand -base64 32` key on any server still open. A generator key has no `=`, so the two forms never overlap. The agent kept this branch because it costs nothing and protects any environment that did have a valid key.
- A short or multi-line key fails closed with a reason that never shows the key.

Verified: a fixed vector encrypted by the old code still decrypts and matches its fingerprint; an alphanumeric key round-trips; short and multi-line keys are refused.

## Deleting a verification

User request: "add delete verification to the verification detail page so they can delete it".

Built the same day:

- Backend mutation `deleteGhanaCardVerification(id: ID!): ID!`, behind a new permission `ghanaCardVerification.delete` ("Delete Verifications"). Staff can delete only verifications they can see.
- It deletes the private photo first, then the record with its encrypted PIN and NIA record. If storage fails, nothing is deleted. A pending link stops working.
- A verification NIA is checking cannot be deleted (409); the delete is guarded on status, so a check that starts between the read and the delete also refuses.
- The security audit records `GHANA_CARD_VERIFICATION_DELETED` with who deleted it and the ID, never the contents.
- The card's daily check count stays spent; deleting does not give checks back.
- Frontend: a "Delete verification" button on the verification detail page for staff with the permission, hidden while NIA is checking, with a confirmation dialog. After deleting, the app returns to the list and drops the record from its cache.
- Administrators whose role holds `*` have the permission. Officers need it granted to their role in the admin portal.

Verified on the isolated local stack: an administrator deleted two in-branch checks from the detail page; each record, its stored photo and its list row were gone, and each delete wrote one audit event. A verify-only officer saw no button on their own check, and calling the mutation with their session answered FORBIDDEN, leaving the record and photo in place.
