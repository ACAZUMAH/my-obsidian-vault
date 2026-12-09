# Bora backend upgraded to Mongoose 9 to clear the production dependency audit

Date: 2026-12-09
Source: the user's pasted production CI failure and their answer to a question card in a `bora-capital-backend` Claude Code session, plus the code changed and verified in that session (paraphrased).

Trigger: production CI `yarn audit:production` (`scripts/security/checkProductionAudit.cjs`, `security/audit-exceptions.json` is `[]`) failed on four advisories published 2026-12-01 to 2026-12-08:

- `ws` 1251030 (high, GHSA-37g9-w4hg-h9qr): unbounded automatic pong responses can exhaust memory. Fixed in 8.23.0. Bora is exposed: the public `/subscriptions` graphql-ws server uses `ws`'s `WebSocketServer`.
- `mongoose` 1251556 (high, GHSA-xfcm-rmv3-crmq): several projection forms bypass `sanitizeProjection` and return `select: false` fields. Fixed in 8.24.10. Not exploitable in Bora (no `sanitizeProjection`, no user-controlled projections).
- `mongodb` 1252400 (high, GHSA-77w5-j825-v4qm): with `timeoutMS` set, a timed-out write's reply can reach the next operation on the connection. Fixed in 6.22.0 / 7.8.0. Not exploitable in Bora (`timeoutMS` is not set in code).
- `mongodb` 1252398 (critical, GHSA-qmhq-mh7j-xr7c): a crafted SRV record target can redirect `mongodb+srv://` traffic to another host, and TLS does not stop it. Fixed only in driver 7.8.0. Bora's `.env.default` uses `mongodb+srv://`; exploitation needs control of the DNS answers the app receives.

Constraint found: every Mongoose 8 release up to 8.24.13 pins `mongodb ~6.20.0`, and the last 6.x driver (6.22.0) does not fix the critical advisory. Forcing driver 7 under Mongoose 8 is unsupported. Only Mongoose 9 (`9.13.3` depends on `mongodb ~7.9`) clears it.

Options the agent offered: (a) upgrade to Mongoose 9, clearing all three Mongo advisories, consistent with the repository's history of clearing advisories rather than excepting them (`015b8cb5` emptied the exceptions file); (b) stay on Mongoose 8.24.13 with a `mongodb 6.22.0` resolution and a dated exception for the critical advisory, plus switching production to a `mongodb://` host list. The user chose "Upgrade to Mongoose 9".

Changes (uncommitted at recording):

- `ws` `^8.23.2`; the stale `ws@8.21.1` lock entry was removed so `@google/genai` and the codegen packages share 8.23.2.
- `mongoose` 9.13.3 (exact), bringing `mongodb` 7.9.1 and `bson` 7.3.4.
- `FilterQuery` and `RootFilterQuery` renamed to Mongoose 9's `QueryFilter` (20 files).
- `new: true` replaced by `returnDocument: 'after'` everywhere (src, scripts, test expectations). Mongoose 9 converts `new` the same way but calls `process.emitWarning` on every `findOneAndUpdate`, which would have filled production stderr.
- `userUpdateOptions.projection` became the string `'-password -refreshToken'` (same fields at runtime). Mongoose 9 narrows result types from object projections; the string form keeps the existing `UserDocument` typing for all update callers, as `getUserById`'s `.select('-password')` already does. `ADMIN_DEPOSIT_PROJECTION` gained `as const` so its exclusions type correctly.
- Paystack webhook inbox ids typed `Types.ObjectId` instead of `unknown`; nullable GraphQL wallet inputs (`label`, `accountName`, `bankCode`) passed to `WalletModel.create` as `?? undefined` (no schema defaults or `required`, so reads are unchanged); the mobile-wallet migration's `find` uses `WalletType.MOBILE_MONEY`; a campaign dispatch loop variable is typed from `dispatchCampaignBatch`'s parameter.
- Tests: five model index specs no longer expect `background: true` (Mongoose 9 stopped adding it; MongoDB ignores it since 4.2, and Mongoose's `isIndexEqual` never compared it). The KYC lifecycle spec's fake `findOneAndUpdate` now applies string exclusion projections as well as object ones.
- Index risk left open: the app builds indexes through Mongoose `autoIndex` (`createIndex` per schema index). Existing production indexes were declared with `background: true`; re-declaring them without it is expected to be a server no-op, but that was not exercised against a real MongoDB.
- Runtime review: the `pre` hooks are synchronous throws without `next()`; no update pipelines, numeric `ObjectId`s, removed APIs or Mongoose UUID fields; every `isValidObjectId` call gets a string; driver 7 `withTransaction` still returns the callback's result.

Verification: `tsc --noEmit` clean over src, tests and scripts; `yarn run check` passed (Prettier, build, full Jest at 226 suites and 2197 tests under Node 26, and `yarn audit:production` at 0 critical, 0 high, 0 moderate, 0 low); no Mongoose deprecation warnings in the test run. The first full run failed 7 tests in 6 suites (the `background` index expectations and the KYC fake's projection), fixed as above. Not exercised: a real MongoDB (staging deploy is the first run on driver 7), and production CI itself.
