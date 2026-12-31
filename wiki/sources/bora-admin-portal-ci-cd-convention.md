---
type: source
status: active
created: 2026-10-19
updated: 2026-12-31
tags: [bora-capital, admin-portal, ci, github-actions, netlify, correction]
sources:
  - ../../raw/sources/2026-10-19-bora-admin-portal-ci-cd-convention.md
  - ../../raw/sources/2026-12-11-web-ci-builds-in-deploy-job-correction.md
  - ../../raw/sources/2026-12-11-web-ci-jobs-layout-correction.md
  - ../../raw/sources/2026-12-11-bora-admin-portal-production-to-digitalocean.md
  - ../../raw/sources/2026-12-11-bora-do-static-sites-build-from-source.md
  - ../../raw/sources/2026-12-11-bora-ci-bakes-envs-correction.md
  - ../../raw/sources/2026-12-11-say-unknown-instead-of-guessing.md
  - ../../raw/sources/2026-12-31-bora-portal-netlify-toml-removed.md
source_date: 2026-10-19
ingested: 2026-10-19
confidence: high
---

# Bora Admin Portal CI/CD Convention

## Source

- Raw file: [Bora admin portal CI/CD convention](../../raw/sources/2026-10-19-bora-admin-portal-ci-cd-convention.md)
- Date: 2026-10-19
- Author: User corrections, implemented by the agent
- Ingested: 2026-10-19

## Core Claims

- Web portal CI/CD copies the `livelycura-pharmacy-portal` workflows: a PR `ci.yml` calling a reusable CI workflow, plus self-contained `staging.yml` (push to `develop`) and `production.yml` (push to `main`), each with a build job that uploads `dist/` as an artifact and a deploy job with `environment:` that runs `netlify-cli deploy --prod` against its own site.
- API URLs are repository-level variables with the environment in the name (`STAGING_API_BASE_URL` / `PRODUCTION_API_BASE_URL` in the pharmacy portal, `STAGING_API_URL` / `PRODUCTION_API_URL` in the Bora admin portal). Never hardcode API URLs in workflow YAML, and never use one variable name scoped per GitHub environment.
- Secrets are repository-level and environment-named: `NETLIFY_AUTH_TOKEN`, `NETLIFY_STAGING_SITE_ID`, `NETLIFY_PRODUCTION_SITE_ID`. GitHub environments carry only protection rules, such as production reviewers.

## Jobs Layout Confirmed (2026-12-11)

Source: [raw evidence](../../raw/sources/2026-12-11-web-ci-jobs-layout-correction.md). User words: "every fucking ci has jobs has steps", reusable "install, format, build, test", production "build for production, deploy to production", "even fucking foundary we started recently".

- The Core Claims stand. Web CI/CD is split into jobs: `ci_reuseable.yml` runs `install`, then `lint-format`, `build` and `test`, then a `ci` job that gates on all of them; `production.yml` (and `staging.yml`) runs `ci`, `build-production` (build with the environment's variables, upload the bundle) and `deploy-production` (download, deploy). Copy `LivelyCura/livelycura-admin-portal/.github` (the same in `livelycura-pharmacy-portal` and Foundry's `imperium-vault-gaurd`), including `.github/actions/setup-dependencies` and `.github/scripts/report-tests.mjs`.
- Withdrawn: earlier the same day an agent recorded `compflow-client-portal`'s single-job CI (build inside the deploy job) as the user's template ([raw evidence](../../raw/sources/2026-12-11-web-ci-builds-in-deploy-job-correction.md)). The user rejected it; compflow has nothing to do with other projects' CI.
- On DigitalOcean App Platform, whose static sites deploy only from git, `deploy-production` force-pushes the downloaded bundle as the whole `production-build` branch and runs `doctl apps create-deployment <app id> --wait`. The static site sources that branch with no build command, output directory or environment variables, and stays on the free tier at the same address. First used for `bora-ghana-card-verification` (secrets `DIGITALOCEAN_ACCESS_TOKEN`, `DIGITALOCEAN_PRODUCTION_APP_ID`; repository variable `PRODUCTION_API_BASE_URL`).

## Useful Details

- The Bora backend follows the same naming (`DIGITALOCEAN_STAGGING_BACKEND_ID`, `DIGITALOCEAN_PRODUCTION_BACKEND_ID`).
- Setup for the admin portal is documented in its `docs/admin-portal/CI_CD.md`.
- The owner removed `netlify.toml` from the admin portal on purpose (user, 2026-12-31). Do not restore, stage or commit it, and do not raise it ([raw evidence](../../raw/sources/2026-12-31-bora-portal-netlify-toml-removed.md)).
- Since 2026-12-11 (user instruction) the admin portal's production deploys to a DigitalOcean App Platform static site through the `production-build` branch and `doctl apps create-deployment --wait` (secrets `DIGITALOCEAN_ACCESS_TOKEN`, `DIGITALOCEAN_PRODUCTION_APP_ID`); staging stays on Netlify. Its production domain in the backend constants changes when the app exists ([raw evidence](../../raw/sources/2026-12-11-bora-admin-portal-production-to-digitalocean.md)).
- **Superseded (user, 2026-12-11):** the `VITE_*`-in-DigitalOcean advice below was wrong. The user's design is that CI bakes the environment from GitHub variables and the DigitalOcean static site serves `production-build` as-is (`environment_slug: html`, no build command, no environment variables); the agent's claim that both DigitalOcean apps rebuild from source was an inference it could not verify, since it cannot see the DigitalOcean settings; the Ghana Card app works ([raw evidence](../../raw/sources/2026-12-11-bora-ci-bakes-envs-correction.md); [correction](../../raw/sources/2026-12-11-say-unknown-instead-of-guessing.md)).
- Rule (user, 2026-12-11): when a cause sits in a system the agent cannot see, say it does not know why, state only what was verified, and name the one place to look; do not flip positions without new evidence ([raw evidence](../../raw/sources/2026-12-11-say-unknown-instead-of-guessing.md)).
- ~~Withdrawn:~~ DigitalOcean builds the Bora static sites from source, with the `VITE_*` variables set in the DigitalOcean app at build time; CI's `production-build` push and `doctl` call only trigger that rebuild, and the served bundle is DigitalOcean's. The admin portal needs `VITE_API_URL`, `VITE_APP_ENV` and optionally `VITE_WS_URL` there (the verification app needs `VITE_API_BASE_URL`). Never tell the user to switch an app's source to `production-build` ([raw evidence](../../raw/sources/2026-12-11-bora-do-static-sites-build-from-source.md)).
- Since 2026-12-11 (user: "Yes, split it") the admin portal's `reusable.yml` follows the jobs layout with npm: `Install` (marker lookup, `npm ci` into an exact `node_modules` cache via `.github/actions/setup-dependencies`), `Lint and Format` (lint, format, `codegen:check`, `security:scan`, `security:audit`), `Build Web` (`tsc -b` + `vite build`, replacing the separate typecheck), two `Test` shards, and the gating `CI Pipeline`. The required branch check becomes `ci / CI Pipeline`.

## Hardening Found When Copying It (2026-12-08)

Provenance: agent findings, not a user directive. Two independent agent reviews of the Imperium Vault Guard website's copy of these workflows produced them, with adversarial verification and local reproduction. None has yet been observed on a real GitHub run. They apply to the reference `livelycura-pharmacy-portal` too.

- **Deploy order is not push order.** A job joins a job-level `concurrency` group only when the deploy job's `needs` finish. Under GitHub's default `queue: single`, a newly waiting job cancels the one already waiting. A revert that skips CI through the "already passed" marker, or a re-run of an old run, can then deploy an older `dist/` over a newer one, or cancel the newest deploy. Fix used in the website:
  - A `Check Latest Commit` job runs before the environment job and lets the deploy run only while `github.sha` is still the branch head. A stale run then records no deployment and asks no reviewer.
  - The deploy job repeats the check inside its concurrency group.
  - The group sets `queue: max`. actionlint 1.7.12 does not know that key yet, so it is ignored in `.github/actionlint.yaml`.
- **The marker lookup trusts fork pull requests.** A fork's pull request runs its own copy of the workflow, so it can upload a `ci-passed-<fingerprint>` artifact for code it never checked. Only accept artifacts whose `workflow_run` is non-null and whose `head_repository_id` equals `repository_id`.
- **Leaving `CHANGELOG.md` out of the fingerprint is sound only while no check reads it.** The reference achieves that by listing it in `.prettierignore`, and a copy must keep that entry.
- **netlify-cli:**
  - Pin an exact version. The website uses 17.38.1, which ships a shrinkwrap.
  - Install it in its own step, with no secrets in that step.
  - Pass `NETLIFY_AUTH_TOKEN` and the site ID only to the steps that use them.
- **Environment reviewers do not gate repository-level secrets.** Any workflow on any branch can read repository secrets, so production reviewers protect the job, not the Netlify token. Gating production needs two things:
  - the production token held as a `production` environment secret;
  - the token left at repository level, which staging uses, unable to reach the production site.

  That departs from this convention, so the decision is open with the team.
- **Marketing sites with a single indexable origin:**
  - The production build fails unless `robots.txt` allows crawling.
  - The staging build refuses a site URL that is empty, not https, not a bare origin, or the production host with or without `www`. It reads the production origin from the code instead of typing it again.

## Connections

- [[../projects/livelycura-pharmacy-portal|LivelyCura Pharmacy Portal]]
- [[../projects/bora-capital-backend|Bora Capital Backend]]
- [[../syntheses/software-development-operating-manual|Software Development Operating Manual]]
- [[../projects/imperium-vault-guard|Imperium Vault Guard]]

## Contradictions Or Tensions

- An agent's 2026-12-11 note that the deploy job should build (`compflow-client-portal`) contradicted the Core Claims; the user rejected it the same day and confirmed the jobs layout. Resolved in favour of the Core Claims.

## Open Questions

- None.
