# Foundry Customer Auth Decisions

- Date: 2026-12-01
- Source: User answers to agent questions in Claude Code, before Foundry Phase 1 slice 2
- Project root: `/Users/acazumah/Documents/Foundry/Foundry-Backend`

## Questions And Answers

- Sessions: "Revocable sessions (Recommended)" — 15-minute access token plus a rotating refresh token stored hashed in the database, instead of LivelyCura's single 50-day JWT.
- Password hashing: "Argon2id (Recommended)" instead of bcrypt.
- Email provider: "Resend (Recommended)", with `RESEND_API_KEY` and `EMAIL_FROM_ADDRESS` added to `.env.default` for the user to fill.

## Same-Session Instruction

> Fix lookup, then auth

## Evidence Boundary

Establishes the user's choices for Foundry customer authentication. The agent chose emailed codes (rather than links) for verification and reset because Foundry is multi-tenant and no per-tenant portal URL exists yet.
