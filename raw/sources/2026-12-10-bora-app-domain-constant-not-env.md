# Bora app domains are code constants, not env variables

Date: 2026-12-10
Source: direct user correction in a Claude Code session (quoted), plus the agent's change and verification.

Trigger: the backend read the Ghana Card verification app's address from a new env variable, `GHANA_CARD_VERIFICATION_APP_URL`, and answered 503 when sending a link while it was unset. The user pasted that reader and said: "it's not everything you have let them come from envs you can fucking see the how I did for the admin portal so why the fuck do thing is a better options".

Rule: Bora's client app domains are literals in `src/common/constants/index.ts`, like `adminPortalApp.domain` (`https://admin-bora-capital.netlify.app`), and the same literal goes in `productionWhitelist`. Copy the existing pattern rather than adding configuration.

Changed the same day (uncommitted at the time of writing):

- `ghanaCardVerificationApp.domain` is `https://bora-ghana-card-verification.netlify.app`, named after the repository. The agent chose it; the Netlify site must use that name, or the constant changes to the real address.
- `productionWhitelist` lists that address as a literal.
- `GHANA_CARD_VERIFICATION_APP_URL`, its reader, and the "verification app address is missing" 503 were removed from code, tests, `.env.default`, the README and `docs/ghana-card-verification.md`. The frontend README now asks for the Netlify site name instead.

Verified: typecheck, formatting, and the Ghana Card, staff sign-in, GraphQL and security suites (36 suites, 261 tests) passed.
