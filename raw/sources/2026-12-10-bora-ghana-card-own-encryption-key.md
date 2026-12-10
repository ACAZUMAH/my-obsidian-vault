# Ghana Card verification gets its own encryption helper and key, never the wallet's

Date: 2026-12-10
Source: direct user correction in a `bora-capital-backend` Claude Code session (quoted), after a local in-branch check failed.

Trigger: the user's local backend answered a Ghana Card in-branch check with a 500, "Wallet credential encryption is not configured". The agent had encrypted the Ghana Card PIN and NIA record with the wallet credential envelope (`src/security/walletCredentials.ts`, `WALLET_CREDENTIAL_ENCRYPTION_KEY`), which the user's local environment does not set.

User statement: "fucking use a separate helper, I told you to not mix them didn't I".

Correction:

- Every feature owns its own helpers, keys and secrets.
- Never reuse another feature's security helper or key, even when the cryptography would be sound.
- Duplicating code is acceptable.

Built the same day:

- `src/security/ghanaCardEncryption.ts`: AES-256-GCM under `GHANA_CARD_ENCRYPTION_KEY` and `GHANA_CARD_ACTIVE_KEY_VERSION`, with its own HKDF context. Each value is sealed to its verification and field.
- The server refuses a copy of the wallet key.
- A missing or invalid key answers a 503 before NIA is called or a link is texted. The log gives the reason.
- `walletCredentials.ts` is unchanged.

Same message: the user declined to stop local errors reaching Sentry: "forget it we would be moving to posthog later".
