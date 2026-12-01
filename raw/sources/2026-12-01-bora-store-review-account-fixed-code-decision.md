# Bora: store review account with a fixed verification code (owner decisions)

Date: 2026-12-01
Source: the owner's reply in a Claude Code session on `bora-capital-backend`, answering the agent's design proposal for an App Store / Play Store review account. The account's phone number, email address, fixed code and password are deliberately not recorded here.

## What the agent proposed

- One known phone number (exact `+233` stored form) gets one fixed six-digit code instead of a random one, issued through the normal challenge, so expiry, attempt limit, single use and the request/purpose/client binding still apply. Nothing is sent by SMS or email for a fixed code, and each fixed code issued writes a security audit event.
- Phone number and code read from two new environment variables (`REVIEW_ACCOUNT_PHONE_NUMBER`, `REVIEW_ACCOUNT_CODE`).
- Decision 1: withdrawal and Mobile Money wallet codes stay random and are sent as usual, because they move or route real money.
- Decision 2: the review account's fixed codes skip the code-send cooldown, because nothing is sent and a shared login otherwise reaches one-hour waits after about eight code requests in a day.
- Decision 3: how the production account is created.
- Reference: LivelyCura's `checkTestUser` in `livelycura-backend/src/services/auth/completeLoginWithToken.ts` hardcodes a phone and code pair and skips the stored-code check at verification.

## The owner's words (verbatim)

> so first of there is no need for new environments like REVIEW_ACCOUNT_PHONE_NUMBER= and REVIEW_ACCOUNT_CODE= for the feature to work, I don't see the necessity
>
> 1. yeah sure
> 2. yeah do that
> 3. I have already created the account in production tho
>
> it's for testing so app store or playstore wouldn't do anything that poss those ricks

## What this settles

- The review account's phone number and fixed code are constants in the backend source, as in LivelyCura, not environment variables.
- Withdrawal and Mobile Money wallet codes for the review account stay random and are sent as usual.
- The review account's fixed codes have no code-send cooldown.
- The owner created the production account; no production script is needed.
- The owner accepts the risks the agent raised (the fixed code is guessable, and forgot-password with it lets anyone who knows the account's email reset its password), because the account is for store review and testing only.
