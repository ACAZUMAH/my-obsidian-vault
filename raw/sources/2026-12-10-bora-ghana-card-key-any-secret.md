# Ghana Card key accepts the owner's generator keys; wallet key format risk

Date: 2026-12-10
Source: direct user statements and decision in a `bora-capital-backend` Claude Code session (quoted), plus the agent's verification.

Trigger:

- The user set `GHANA_CARD_ENCRYPTION_KEY` and every check answered 503. The log said "GHANA_CARD_ENCRYPTION_KEY must be 32 random bytes in base64".
- The user showed the key generator they use, a web tool set to "Alphanumeric Only" at 256 bits, and said: "the key is 256 fucking bytes, and the wallet keys was generated from same place".

Cause:

- The helper required the text form of exactly 32 bytes in base64, which is 44 characters ending in `=`. That check was copied from the wallet helper.
- An alphanumeric key never contains `=`, so it can never pass, whatever its strength. 256 bits is 32 bytes, so the key's strength was right; only its format failed.

User decision: "Yes, accept them".

Built the same day:

- `src/security/ghanaCardEncryption.ts` accepts any secret of at least 32 characters on one line and uses its text as HKDF input key material. Both the owner's generator keys and `openssl rand -base64 32` work.
- It still refuses a copy of the wallet key.
- The log now gives the reason without the key, for example "is 14 characters; it needs at least 32 random characters".

Verified:

- The helper specs accept a 43-character alphanumeric key and refuse short or multi-line keys.
- On the isolated local stack with an alphanumeric 43-character key, an in-branch check with the NIA record verified, decrypted the record, and was found by a card search.

Open risk, not changed: `src/security/walletCredentials.ts` keeps the strict base64 check. If a server's `WALLET_CREDENTIAL_ENCRYPTION_KEY` is an alphanumeric generator key, these fail there with "Wallet credential encryption is not configured":
- saving a Paystack card authorization
- protecting a payout account number
- charging a saved card

Changing how the wallet helper reads its key would make existing wallet ciphertexts unreadable, so it needs its own careful fix.
