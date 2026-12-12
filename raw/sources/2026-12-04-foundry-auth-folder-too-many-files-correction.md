# Foundry Auth Folder Too Many Files Correction

- Date: 2026-12-04
- Source: Direct user message in Claude Code during the Foundry portal runtime rework
- Workspace: `/Users/acazumah/Documents/Foundry/Foundry-Backend`

## User Message

"you are still fucking writing wrong codes for me, only the auth folder has to many files and I don't know what all that is for and why do you have to verify password when use doesn't exist  verifyPasswordAgainstDummy"

## Context Observed By The Agent

- `src/services/auth` held 26 files (helpers subfolder included). Several existed only to split one step of a single flow into its own file, each with one caller: `createSession` (login), `rotateSession` (refresh), `revokeSession` (logout), `revokeUserSessions` (password reset), `reportAuthDeliveryError` (a pass-through to the logger), `findActivePlatformRoleIds` (a wrapper ported from LivelyCura).
- `verifyPasswordAgainstDummy` ran an Argon2id check on a throwaway hash when no account matched, to hide account existence by timing. Nobody asked for it, and `signupWithEmail` already answers "An account with this email already exists" for any email, so it protected nothing.
- While the message was sent, the user was deleting `verifyPasswordAgainstDummy` and moving the password, JWT and code helpers into `src/common/helpers/index.ts` themselves.

## Evidence Boundary

Establishes the user's rejection of unrequested defensive code and of auth services split into files the user cannot explain. The consolidation plan the agent derived from it was not yet approved when recorded.
