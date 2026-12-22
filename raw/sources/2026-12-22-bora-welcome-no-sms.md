# Bora: the signup welcome is an email, never an SMS

Date: 2026-12-22
Source: owner instruction in a Claude Code session, with uncommitted repository changes in `bora-capital-backend` (`feature/updates`). Not committed as of this record.

## The owner's words (verbatim)

> remove the welcome sms away, it's only supposed to be a a welcome email sent, no sms

## Built (uncommitted)

- `sendSignupWelcomeSms` is deleted. After signup the customer gets the welcome email, the welcome push and the inbox item.
- The push and the inbox item were left as they were, because the owner named only the SMS. The inbox item comes from the owner's 2026-10-01 instruction.
- Nothing changes for other events: deposits and withdrawals go by email, SMS and push, and KYC approval by push. All of them also add an inbox item.
- The mobile app needs no change, so there is no frontend handoff.

## Checks run

- Backend: full jest suite (241 suites, 2,399 tests), `tsc`, prettier and the production dependency audit passed. The welcome test failed before the change, because it saw the SMS, and passes after it.
