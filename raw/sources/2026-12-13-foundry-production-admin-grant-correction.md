# Foundry production admin: build a production-targeted path, not a generic tool

Date: 2026-12-13
Source: user correction in a Claude Code session on Foundry-Backend, relayed by the main agent to the capture agent (paraphrased, not verbatim), checked against the repository's working tree the same day.

## Request and first answer

The user asked for a production Foundry admin user holding the `Platform Super Admin` role. The user keeps separate database variables per environment: `MONGO_URL` for development and staging, `PROD_MONGO_URL` for production.

The agent first pointed the user to `scripts/grantPlatformSuperAdmin.ts`, which connects only to `MONGO_URL`, so run from a developer machine it writes to whatever database the default environment points at, not production.

## Correction (paraphrased)

When the user asks for something to be done in production and has supplied separate environment variables per environment, the agent must build and use a production-targeted path (a script or yarn command that writes to the production database), not hand back a generic tool that silently writes to the default environment's database.

## Fix (repository state at capture)

- New package script `yarn grant:platform-admin:production`, which runs `scripts/grantPlatformSuperAdmin.ts` with `--production --set-password`.
- `--production` connects to `PROD_MONGO_URL` instead of `MONGO_URL`, from a developer machine. It refuses to run, changing nothing, when `PROD_MONGO_URL` is unset. `connectToDb` now accepts an explicit URL (default `MONGO_URL`). `PROD_MONGO_URL` is optional in `src/common/config/env.ts`, must be a `mongodb://` or `mongodb+srv://` string, and is never read by the deployed server, where `MONGO_URL` already is the production database. `.env.default` lists it empty.
- `--set-password` asks for the new password twice at a hidden terminal prompt, checked against the app's password rules, before connecting, so a typo or cancel leaves the database untouched. Only the hash is stored. The password is never an argument and never reaches chat, shell history or logs; the log records the variable name used, ids and flags, never the email or password. It needs a real terminal (TTY).
- The agent still never types or stores a user's real password; the user types it at the prompt.
- Existing commands are unchanged: `yarn grant:platform-admin:dev` (source, `MONGO_URL`) and `yarn grant:platform-admin` (built `dist`, `MONGO_URL`, for use inside a deployed container).
- At capture these changes were uncommitted in the working tree on branch `feat/client-apps`, alongside unrelated client-app work; the repository `AGENTS.md` already describes the production command.
