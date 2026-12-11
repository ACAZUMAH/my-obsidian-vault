# Bora web envs are baked by CI, and DigitalOcean must serve CI's build

Date: 2026-12-11
Source: the user's correction in a Claude Code session, plus the agent's comparison of the live verification site with its CI branch.

User statement (verbatim): "the envs are supposed to configured by ci on github before deploy and that's how it works even in the ghana card project"

This corrects the agent's earlier advice (recorded in `2026-12-11-bora-do-static-sites-build-from-source.md`) to set `VITE_*` variables in the DigitalOcean app.

Evidence about the live state:

- The verification repository's `production-build` branch has only ever carried `assets/index-kcHs9mdn.js` (first run) and `assets/index-C9-Fecvj.js` (later runs); the latest tip, built from `356d3ff` at 15:31:51 UTC, still holds `index-C9-Fecvj.js`.
- verify.boradvisors.com serves an `index.html` identical to the branch's except for the bundle: `assets/index-xZRBvXKL.js`, last modified 15:33:19 UTC.
- The CI bundle embeds `https://api-production-bora-x7evx.ondigitalocean.app` (the GitHub variable, no trailing slash); the served bundle embeds `https://api-production-bora-x7evx.ondigitalocean.app/` (trailing slash), so DigitalOcean rebuilt the app from source with its own value. The admin portal's DigitalOcean build had no `VITE_*` values at all.

Conclusion: the intended design is that CI bakes the environment and the DigitalOcean static site serves `production-build` as-is (`environment_slug: html`, no build command, no environment variables). Both DigitalOcean apps were found building from source instead.
