# Bora DigitalOcean static sites build from source in DigitalOcean

Date: 2026-12-11
Source: the user's correction in a Claude Code session, plus the agent's comparison of served and CI-built bundles.

User statement (verbatim): "when we deployed the ghana card project I did get any issue like this and I followed the same process"

Context: admin.app.boradvisors.com showed the portal's "Portal configuration error — The API URL is not configured." The agent had told the user to switch the DigitalOcean app's source to the `production-build` branch that CI pushes.

Evidence:

- verify.boradvisors.com served `assets/index-xZRBvXKL.js`, whose API address is `https://api-production-bora-x7evx.ondigitalocean.app/` (trailing slash: the value set in the DigitalOcean app). The verification repository's `production-build` branch held `assets/index-C9-Fecvj.js` with the GitHub variable's value (no trailing slash). DigitalOcean's build finished about 90 seconds after CI's push, so CI's `doctl apps create-deployment` only triggers DigitalOcean to rebuild from source.
- admin.app.boradvisors.com served `assets/index-Cfh977vp.js`, built from source with an empty `import.meta.env` (`{}`): no `VITE_*` variable reached DigitalOcean's build.

Conclusion: both apps build from source in DigitalOcean with `VITE_*` variables set in the DigitalOcean app (build time). The verification app reads `VITE_API_BASE_URL`; the admin portal reads `VITE_API_URL`, `VITE_WS_URL` (optional, derived from the API URL as `/subscriptions` when empty), `VITE_APP_ENV`, and optionally `VITE_IDLE_TIMEOUT_MINUTES`, `VITE_SENTRY_DSN`, `VITE_RELEASE`.
