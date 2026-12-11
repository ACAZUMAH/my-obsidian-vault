# Bora admin portal: production moves to DigitalOcean, staging stays on Netlify

Date: 2026-12-11
Source: direct user instruction in a Claude Code session, plus the agent's change in `Kusantec/bora-admin-portal`.

User statement (verbatim): "next is to work on the admin portal, but note that we are only deploying the production there but the staging can be left at netlify. pull everything from the develop"

What was done (uncommitted on `develop` when recorded):

- `develop` was already level with `origin/develop` (`b2ed428`); `main` held only merge commits and was one commit behind.
- `production.yml` keeps its `build-production` job (production `VITE_*` from repository variables, `production-web` artifact). Its `deploy-production` job, still behind the `production` environment's reviewers, now downloads that bundle, force-pushes it as the whole `production-build` branch (`permissions: contents: write`) and runs `doctl apps create-deployment "$APP_ID" --wait` with `digitalocean/action-doctl` pinned to v2.5.2 (`3cb3953159719656269e044e0e24ca16dd2a690f`). Secrets: `DIGITALOCEAN_ACCESS_TOKEN`, `DIGITALOCEAN_PRODUCTION_APP_ID`.
- `staging.yml`, `netlify.toml`, `public/_redirects` and the reusable CI are unchanged; staging still deploys to Netlify.
- `docs/admin-portal/CI_CD.md` and `README.md` describe the split and the App Platform settings: source `production-build` with Autodeploy off, no build command or output directory, type HTML, catchall `index.html`, no environment variables. Stop builds on the old production Netlify site.
- Checks: actionlint clean; format check clean; the production build with the production API address succeeds and the branch root holds only built files (no `package.json`); 711 unit tests pass. Locally on Node 26 every unit test fails with "Cannot read properties of undefined (reading 'clear')" because Node's built-in Web Storage hides jsdom's `localStorage`; `NODE_OPTIONS=--no-experimental-webstorage` fixes the local run, and CI uses Node 22. The local `node_modules` also lacked `pdfjs-dist` until `npm ci`.

Pending: the production app's `ondigitalocean.app` address goes into the backend's `adminPortalApp` constant and production CORS list (replacing `https://admin-bora-capital.netlify.app`) once the user creates the app.
