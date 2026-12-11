# Bora admin portal production subdomain

Date: 2026-12-11
Source: the user's statement in a Claude Code session, plus the agent's DNS and repository checks.

User statement (verbatim): "for the admin https://admin.app.boradvisors.com/"

Context: the user had asked for subdomains for the APIs, the admin portal and the verification app. `api.boradvisors.com` is ruled out because it serves a different server (see `2026-12-11-bora-subdomains-on-boradvisors.md`). The admin portal's production moves to DigitalOcean App Platform; its staging stays on Netlify.

What was set up and changed:

- Bluehost DNS: `admin.app.boradvisors.com` CNAME `octopus-app-72kow.ondigitalocean.app`, the admin portal's App Platform app (checked at ns1.bluehost.com and 1.1.1.1). At the time of the check, DigitalOcean had not yet issued the certificate for the custom name (TLS handshake failed), while the default `ondigitalocean.app` address answered.
- Backend `bora-capital-backend`, branch `feature/updates` (uncommitted at the time): `adminPortalApp.domain` in `src/common/constants/index.ts` became `https://admin.app.boradvisors.com`, and `productionWhitelist` gained it while keeping `https://admin-bora-capital.netlify.app` until production leaves Netlify.
- Admin portal `docs/admin-portal/CI_CD.md`: the DigitalOcean setup table lists the custom domain.

Still separate: the backend's staff invitation email builds its link from the `ADMIN_PORTAL_URL` environment variable, not from `adminPortalApp.domain`.
