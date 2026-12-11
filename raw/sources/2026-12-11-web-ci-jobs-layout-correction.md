# Web CI/CD is split into jobs: install, lint-format, build, test; build-production, deploy-production

Date: 2026-12-11
Source: direct user correction in a Claude Code session (quoted), plus the agent's survey of every workflow on disk by commit author.

Trigger: for `bora-ghana-card-verification` the agent had copied `compFlow/compflow-client-portal`'s CI (one reusable job: install, build, test; a production deploy job that writes `.env`, builds and deploys) and recorded it in the vault as the user's template (`raw/sources/2026-12-11-web-ci-builds-in-deploy-job-correction.md`, published as `ab1e964`). That reading was wrong.

User statement (verbatim, profanity kept): "still fucking wrong, and what are you doing rewriting things in compflow?. what has compflow go to do with what we are working on here?? every fucking ci has jobs has steps

the reusable yml steps:
 1. install: install packages
 2. format: lint format
 3. build: build the project
 4. test: run the tests

the production yml steps:

1. build for production
2. deploy to production

I fucking have in almost all my projects and you still fucking when to do stupid things for me, even fucking foundary we started recently that's all the frontend cis are, how fucking hard is that"

Nothing in the compflow repositories was changed; the agent only read them. The objection is to bringing compflow into this project at all.

The pattern, as on disk (agent survey, 2026-12-11):

- `LivelyCura/livelycura-admin-portal`, `LivelyCura/livelycura-pharmacy-portal` and `Foundry/imperium-vault-gaurd` (the Foundry-folder frontend with CI) share it.
- `ci_reuseable.yml` jobs: `install` (looks up a `ci-passed-<fingerprint>` marker, then `./.github/actions/setup-dependencies` with `lookup-only`), `lint-format` (`yarn lint`, `yarn format:check`), `build` (`CI=false yarn build`), `test` (vitest with a JSON report and `.github/scripts/report-tests.mjs`), and a final `ci` job that fails unless all passed and uploads the marker.
- `production.yml` jobs: `ci` (calls the reusable workflow with `actions: read`), `build-production` (build with `VITE_*` from `vars.PRODUCTION_…` in the step env, upload the `production-web` artifact), `deploy-production` (`needs` CI and the build, `environment: production`, download the artifact, deploy). `staging.yml` mirrors it for `develop`. LivelyCura adds a semantic-release job between CI and deploy.
- The Foundry Foundry-admin-portal and Foundry-tenants-portal repositories have no workflows yet (local and GitHub `main`/`develop`).
- compflow, compflow-client-portal and keks-admin-portal use an older single-job layout; they are not the reference.

Applied the same day (uncommitted): the verification app's CI copies livelycura-admin-portal's files. `setup-dependencies` and `report-tests.mjs` are byte-identical. Differences: no release job (the app has none), one test job instead of two shards (27 tests), PR CI on `main` only (no `develop`), the imperium fork-safe marker filter, and a DigitalOcean deploy: the deploy job downloads `production-web`, force-pushes it as the whole `production-build` branch and runs `doctl apps create-deployment <id> --wait` (secrets `DIGITALOCEAN_ACCESS_TOKEN`, `DIGITALOCEAN_PRODUCTION_APP_ID`; repository variable `PRODUCTION_API_BASE_URL`). Each job's commands were run locally (lint, format check, build, 27 tests and their summary, the production build with the API address, the branch contents); not yet run on GitHub or DigitalOcean.
