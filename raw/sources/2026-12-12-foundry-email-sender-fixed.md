# Foundry backend sends every email from no-reply@imperiumvaultguard.com

Date: 2026-12-12
Source: direct user decision in a Claude Code session (quoted), with the user's own code change.

The user edited Foundry-Backend `src/services/notifications/emails/getEmailFrom.ts` so it returns `${brandName} <no-reply@imperiumvaultguard.com>` instead of reading `EMAIL_FROM_ADDRESS` and throwing when it is unset.

The agent objected before committing: two unit tests failed, every organization's email would go out from the Imperium address, the backend's `AGENTS.md` says platform code never names a tenant, and `EMAIL_FROM_ADDRESS` would stay in `env.ts` unread. It recommended setting `EMAIL_FROM_ADDRESS` in the DigitalOcean app instead.

User statements (verbatim, profanity kept):

- "fucking push what I did don't change anything"
- "fucking update the test, I don't see why I have to put that on an env. the email is always going to be no-reply@imperiumvaultguard.com no matter the brand"

Applied the same day on branch `fix/email-sender` (from `develop`): `5994cb4 fix(emails): send from no-reply@imperiumvaultguard.com` (the user's change, unaltered) and `8971cbc test(emails): expect the fixed no-reply@imperiumvaultguard.com sender` (the unit test now expects the fixed address and the "refuses without EMAIL_FROM_ADDRESS" test is gone; the signup integration test expects the new From). Unit tests 45 and integration tests 95 pass. `EMAIL_FROM_ADDRESS` is still declared in `env.ts`, `.env.default` and the integration test setup, unread.
