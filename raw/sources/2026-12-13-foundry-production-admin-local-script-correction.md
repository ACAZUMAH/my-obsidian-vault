# Foundry production admin: a local Bora-style script, never a committed command

Date: 2026-12-13
Source: user rejection and rule in a Claude Code session on Foundry-Backend, relayed by the main agent to the capture agent (paraphrased, not verbatim). The capture agent checked the Foundry-Backend working tree and the Bora Capital backend reference the same day. No email address, password, connection string or other secret is recorded here.

Supersedes the "Fix (repository state at capture)" section of [2026-12-13-foundry-production-admin-grant-correction.md](2026-12-13-foundry-production-admin-grant-correction.md). That file's request and its production-targeted-path correction still stand.

## Rejection

The user rejected the committed-command design recorded earlier the same day: the `yarn grant:platform-admin:production` package script (`scripts/grantPlatformSuperAdmin.ts --production --set-password`), `PROD_MONGO_URL` added to `src/common/config/env.ts` and `.env.default`, and `connectToDb` taking an explicit URL. All of it was reverted before any commit; none of it reached git.

## Rule (paraphrased)

- Nothing about granting production access is ever committed.
- When the user asks for production setup scripts, the agent first looks at how the user wrote them in their own projects (the Bora Capital backend's gitignored `scripts/<purpose>_production/` folders) before designing anything. Production access and credential scripts stay local.
- The earlier correction stands: when the user supplies separate production environment variables, the agent builds a production-targeted path. The mechanism is the Bora-style gitignored folder, not a committed command.

## Reference: Bora Capital backend `scripts/admin_production`

- A gitignored folder (listed in `.gitignore`) holding `createAdministrator.ts`, `README.md`, `constants/index.ts` (the administrator's details), `helpers/index.ts` (`requiredEnvironmentValue`, `assertNotLocalDatabase`) and `interfaces/index.ts`.
- Run by hand: `yarn ts-node -r tsconfig-paths/register scripts/admin_production/createAdministrator.ts`.
- It reads `PROD_MONGODB_URI` straight from `process.env` and refuses a value equal to the local `MONGODB_URI`. The variable is not in the env schema or `.env.default`, and `package.json` has no entry for the script.

## Foundry-Backend state (checked 2026-12-13, branch `feat/client-apps`)

- A local, gitignored `scripts/admin_production/` with the same five files and the same run command. `createAdministrator.ts` reads `PROD_MONGO_URL` from `process.env` (the developer's local `.env`, loaded by `dotenv/config`), refuses a missing value or one equal to `MONGO_URL`, validates the details before connecting, and connects with `mongoose.connect` directly.
- It creates the account, or promotes an existing one, to `Platform Super Admin` in production. It sets the password from `constants` only when the account has none, checked against the app's password rules before any write, and keeps an existing password. It refuses a disabled account and changes nothing on any validation failure. Its log never includes the email or the password.
- Sign-in still emails a code, so the administrator still needs working production email (Resend) to sign in.
- The only tracked change is the `.gitignore` entry `scripts/admin_production` (under a comment). `PROD_MONGO_URL` appears nowhere in `src`, `.env.default` or `package.json`; `connectToDb` takes only Mongoose options; `package.json` keeps only `grant:platform-admin` and `grant:platform-admin:dev`; the committed `scripts/grantPlatformSuperAdmin.ts` (`MONGO_URL` only, no password) is unchanged.
