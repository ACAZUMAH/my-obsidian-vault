# Ghana Card verification system uses staff login

Date: 2026-12-10
Source: the user's answer ("Staff login") to a question card in a `bora-capital-backend` Claude Code session, after the agent's plan for rebuilding the Ghana Card verification as its own project (paraphrased).

Question: access to the standalone system by staff login, or by a page that asks for the shared secret.

Agent's recommendation: staff login. A shared secret cannot deliver the proposal's user management, role-based access, per-officer audit logs, branch scoping or per-officer reports; one officer cannot be revoked without locking out everyone; and a leaked key spends the client's NIA checks with no trace of who ran them.

Decision: staff login. The plan's starting design is admin-created accounts (no self-signup), password plus an SMS one-time code, short access tokens with rotating refresh tokens, and permission-based roles (admin, branch officer, supervisor or compliance), scoped by branch. These details are the agent's proposal, not yet confirmed by the user.
