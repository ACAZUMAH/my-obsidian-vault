# An app's client key is a code constant, not an environment variable

Date: 2026-12-13
Source: the user's own words in a Claude Code session on the Foundry workspace, relayed verbatim by the main agent, plus the agent's same-day check of the reference project. No secret is recorded here; client keys are public identifiers sent on every request.

## User's words (verbatim)

> is the client key not supposed to fetched from by the org it self, why do I have to add a key to the env. I already worked on something like that, the check check city app

## Context

For Foundry slice 3 the agent made the Imperium website read its `client` header from a new `VITE_CLIENT_KEY` environment variable. A review then found the deploy workflows never passed that variable to the build.

## Reference check (2026-12-13)

- `livelycura-check-city-app/src/constants/index.ts`: `export const CLIENT_NAME = "CHECK_CITY_STOREFRONT";`
- `livelycura-check-city-app/src/apollo/client.ts` sends `client: CLIENT_NAME` on HTTP and WebSocket requests.
- `livelycura-backend/src/middlewares/veryClient.ts` resolves the header: a built-in app, a marketplace, or `resolveCustomAppRequestContext`, which finds the registered custom app and its organization in the database.

## Rule (as applied)

An organization's own app identifies itself with a fixed key written in its code (a constant), the same in every environment. The backend resolves the organization from that key; the app never needs an organization id or an environment variable for it. The key is registered for the organization in the admin portal of each environment.
