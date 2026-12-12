# Foundry Refresh-Token Reuse Grace Decision

- Date: 2026-12-04
- Source: Direct user exchange in Claude Code during the Foundry portal runtime rework
- Workspace: `/Users/acazumah/Documents/Foundry`
- Follows: `raw/sources/2026-12-03-foundry-portal-runtime-decisions.md` (decision 3, the reuse grace window, adopted in principle)

## Exchange

1. The user asked: "what grace window?"
2. The agent explained the problem: Foundry-Backend retires a refresh token on each refresh and revokes the whole session when a retired token comes back. Two tabs sharing one stored session can both refresh with the same token, or a browser can lose the answer to a refresh, and either case logs the user out with no attacker involved. The portals' Web Lock and cross-tab code, which the user rejected, were the only guard. The agent proposed a 30-second window and three answers inside it: (1) the repeat gets the same next refresh token and a fresh access token; (2) refuse without revoking; (3) issue another new pair. It recommended (1).
3. The user asked: "I get but why must I get same access token and refresh token when I send a previous token. when I send a refresh token for a new access token, shouldn't new access and refresh token come back so the old ones goes"
4. The agent clarified:
   - Every real refresh still returns a new access token and a new refresh token, and the old refresh token dies. Every answer, the repeat included, carries a freshly signed access token; only the refresh token repeats.
   - The repeat is the same exchange arriving twice (another tab, or a lost answer). Giving it a brand-new refresh token (option 3) forks the chain: with one current token per session, the second token cancels the first, and whichever tab writes shared storage last decides whether the session survives.
   - The user's model can work as a "token family" (both new tokens kept alive until one is used), at the cost of more state and two valid refresh tokens for a while.
   - The backend need not store the next token to hand it back; it can compute it from the presented token with a server-only secret, so the database keeps only hashes.
   - It asked: option 1, or the token family?
5. The user answered: "okay go on"
6. The agent stated it took this as approval of option 1: within 30 seconds, a repeated refresh token gets the same next refresh token and a fresh access token; after the window, reuse still revokes the session; every normal refresh still returns a new pair and retires the old one.

## Evidence Boundary

Establishes the user's choice of option 1 over a token family for Foundry-Backend's refresh-token reuse window, with the user's rule kept that a real refresh always returns a new pair. The 30-second length was the agent's proposal, accepted with the option. It does not authorize later rework steps; those still need their own go-ahead.
