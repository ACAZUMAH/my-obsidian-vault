# Bora staff invitation link comes from the admin portal constants

Date: 2026-12-11
Source: the user's answer in a Claude Code session.

Question put to the user: staff invitation emails built their setup link from the `ADMIN_PORTAL_URL` environment variable instead of the admin portal domain constant; should they use the constant? The agent noted that a single constant would also send staging invitations to the production portal, so staging needs its own address.

User answer (verbatim): "Yes, use the constant"

What changed in `bora-capital-backend` (branch `feature/updates`, uncommitted at the time):

- `src/services/staff/sendStaffInvitationEmail.ts` no longer reads `ADMIN_PORTAL_URL`. The setup link starts with `stagingAdminPortalDomain` (`https://staging-admin-bora.netlify.app`) on staging, `localAdminPortalDomain` (`http://localhost:5173`, the portal's Vite dev server) in development, and `adminPortalApp.domain` (`https://admin.app.boradvisors.com`) otherwise. All three are literals in `src/common/constants/index.ts`.
- New unit test `tests/unit/services/staff/sendStaffInvitationEmail.spec.ts` covers the three environments and a rejected send.
- The admin portal repository dropped its live mentions of `ADMIN_PORTAL_URL` (README, router comment, test plan, API contract, e2e harness backend environment); its dated audit reports were left as historical records.
