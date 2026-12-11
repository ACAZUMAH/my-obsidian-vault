---
type: source
status: active
created: 2026-10-19
updated: 2026-12-11
tags: [bora-capital, admin-portal, ci, github-actions, netlify, correction]
sources:
  - ../../raw/sources/2026-10-19-bora-admin-portal-ci-cd-convention.md
  - ../../raw/sources/2026-12-11-web-ci-builds-in-deploy-job-correction.md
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

## Correction: The User's Own Template (2026-12-11)

Source: [raw evidence](../../raw/sources/2026-12-11-web-ci-builds-in-deploy-job-correction.md). User words: "is that fucking how I write cis in my other projects?? you fucking deploy without building".

- The canonical web CI/CD is `compFlow/compflow-client-portal`, byte-identical in `compflow` and `keks-admin-portal`, all authored by the user. Copy its three files as they are: `ci.yml` (pull request and push to `[main, develop]`), `ci_reuseable.yml` (install, `CI=false yarn build`, `yarn test --u`; tag-pinned actions, no lint, audit, permissions or concurrency) and `production.yml`.
- The production deploy job builds what it ships: it writes `.env` in a "Create environment file" step from `vars.PRODUCTION_API_BASE_URL`, runs `CI=false yarn build`, then deploys `dist/`. There is no separate build job, no artifact, and no build on the hosting side.
- The build-job → artifact → deploy-job layout in the Core Claims above, and the `bora-admin-portal`, current `livelycura-pharmacy-portal` and `imperium-vault-guard` workflows, are agent-written. Do not copy them for a new web app.
- On DigitalOcean App Platform, whose static sites build only from git, the deploy step force-pushes the built `dist/` to a `production-build` branch and runs `doctl apps create-deployment <app id> --wait`. The static site sources that branch with no build command or output directory and no environment variables, and stays on the free tier at the same address. First used for `bora-ghana-card-verification` (secrets `DIGITALOCEAN_ACCESS_TOKEN`, `DIGITALOCEAN_PRODUCTION_APP_ID`).

## Useful Details

- The Bora backend follows the same naming (`DIGITALOCEAN_STAGGING_BACKEND_ID`, `DIGITALOCEAN_PRODUCTION_BACKEND_ID`).
- Setup for the admin portal is documented in its `docs/admin-portal/CI_CD.md`.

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

- The 2026-10-19 Core Claims name `livelycura-pharmacy-portal` and a build → artifact → deploy layout as the pattern. The user's 2026-12-11 correction supersedes the layout: the deploy job builds, as in `compflow-client-portal`. The environment-named variable and secret rule still holds.

## Open Questions

- None.
