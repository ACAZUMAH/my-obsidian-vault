# Foundry backend answers GET / with "Hello world!", as the reference backends do

Date: 2026-12-12
Source: direct user correction in a Claude Code session (quoted).

Trigger: the user opened the Foundry backend at `http://localhost:8080/` and got the 404 body `{"data":null,"error":{"message":"Unable to find the requested resource!","details":null}}`.

User statement (verbatim, profanity kept): "why the fuck am I getting error on http://localhost:8080, it should return hello world. why can't fucking follow existing projects flow"

What the agent found: Foundry-Backend's `src/servers/createExpressApp.ts` registered no `GET /` handler, so the root fell through to the 404 handler. The reference backends end `createExpressApp` with one: `LivelyCura/livelycura-backend` `app.get("/", …)` sending `"Hello world!"`, and `Kusantec/bora-capital-backend` answering `{ message: 'Hello World!' }` (plus its own `/health`).

Applied the same day (uncommitted): `createExpressApp` now ends with `app.get("/", (_req, res) => { res.send("Hello world!"); })`, as LivelyCura does, and `tests/integration/app/startApp.test.ts` checks it. Type check, lint, format and the app integration tests (18) pass.
