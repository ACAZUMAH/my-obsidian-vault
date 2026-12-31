# Bora sign-in says when an account has no access

Date: 2026-12-31
Source: owner instruction in a Claude Code session on the Bora repositories.

## The owner's words (verbatim)

> then the user should get that feed back not invalid credentials

## Context

The owner could not sign in to the staging admin portal, before or after a password reset, and saw only "Invalid credentials". The server's own record said that the password was right and that the account had no accepted staff record. Backend `48f5973` (2026-12-30, on staging, not in production) had given both cases one answer, so that a stranger could not learn that a password was right.

## Resolution

- `signin` answers a right password for an app the account cannot use with `FORBIDDEN` "You do not have access to <app name>.", on every app. A wrong password and an unknown number stay `BAD_REQUEST` "Invalid credentials".
- The admin portal and the Ghana Card app say that the password is correct and that access is missing.
- Unchanged: each refusal counts towards the lock (5 in 15 minutes for one phone number), and the audit row keeps the real reason.
- The customer app needs no change: it already shows the server's sentence. Its handoff of 2026-12-31, already sent, still describes the old answer, so the next handoff corrects that line.
