# Ghana Card per-card daily limit kept, keyed under Ghana Card's own key

Date: 2026-12-10
Source: direct user decision in a `bora-capital-backend` Claude Code session (quoted), plus the agent's verification.

Context:

- The user asked "what per card daily limit". The agent explained the two limits from the 2026-12-09 verify page: 5 checks per Ghana Card and 100 for all of Bora, both per 24 hours.
- The agent explained why they existed: the page had no login, and every NIA call is billed. With staff sign-in and audit now in place, the per-card limit remains the guard against an officer or a stolen staff session probing a card.
- The agent recommended keeping that limit and keying it with a Ghana Card key instead of `NIA_MERCHANT_KEY`.
- The agent also flagged that the 100-a-day cap is an agent-picked number, not one the user set.

User statement: "Keep it".

Built the same day:

- The card's lookup key (the limit key and the verification-history search key) is an HMAC of the PIN under a subkey of `GHANA_CARD_ENCRYPTION_KEY` (`getGhanaCardKey` in `src/security/ghanaCardEncryption.ts`). It used to be an HMAC under `NIA_MERCHANT_KEY`.
- Rotating NIA's credentials no longer touches card limits or search. Searching by card no longer needs NIA configured.
- A Ghana Card key rotation must recompute `ghanaCardKey` from the decrypted PINs.

Verification:

- Full backend jest passed except one load-related timeout in an unrelated subscription spec, which passed when rerun alone.
- On the isolated local stack: 5 checks on one card passed, the 6th answered 429, and a lower-case search by that card found all 5.

Still open: the 100-a-day cap for all of Bora is an agent default the user has not set.
