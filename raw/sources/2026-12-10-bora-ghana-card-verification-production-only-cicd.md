# Ghana Card verification frontend deploys to production only

Date: 2026-12-10
Source: direct user statement in a Claude Code session (quoted), plus the agent's build and verification.

User request: "add the ci/cd to it while I create the github repo, there no need for staging and production we just doing for only production".

Built the same day in `bora-ghana-card-verification`, following the admin portal's GitHub Actions and Netlify pattern without its staging half:

- `.github/workflows/ci.yml` runs `reusable.yml` on pull requests to `main`. It checks the generated GraphQL types against the committed schema, formatting, lint, types, tests and the build, and audits runtime dependencies.
- `.github/workflows/production.yml` runs on every push to `main`. It runs the same checks, builds with `VITE_API_BASE_URL` set to the production API, then deploys `dist/` with the Netlify CLI after the GitHub `production` environment allows it.
- The API address defaults to the production DigitalOcean host the admin portal uses. The optional repository variable `PRODUCTION_API_BASE_URL` overrides it.
- Repository settings needed: secrets `NETLIFY_AUTH_TOKEN` and `NETLIFY_SITE_ID`, and the `production` environment (with reviewers if deploys need approval). Netlify's own builds stay off.
- The project uses yarn (`yarn.lock`), unlike the admin portal's npm. The audit script reads `yarn audit`'s JSON summary and fails when no summary arrives, so an audit that could not run never passes as clean.
- `netlify.toml` serves `index.html` for every route and sends `Referrer-Policy: no-referrer`, because customer links carry their token in the path (`/v/<token>`) and the card reader loads files from a CDN. It also allows the camera only for the app itself.
- The backend's production `GHANA_CARD_VERIFICATION_APP_URL` must be the Netlify site's address. It starts the SMS links and puts the site on the production CORS list.

Verified locally: every CI step passed, the audit failed closed with a broken `yarn`, a production build carried the API host, and actionlint passed. Not yet run on GitHub, because the repository did not exist yet.
