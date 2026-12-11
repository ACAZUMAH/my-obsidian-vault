# Web CI/CD: the user's own template builds inside the deploy job

Date: 2026-12-11 (session that began 2026-12-10)
Source: direct user corrections in a Claude Code session (quoted), plus the agent's comparison of the user's projects by commit author.

Trigger: the Bora Ghana Card verification app (`bora-ghana-card-verification`) had an agent-written CI: a SHA-pinned `reusable.yml` with format, lint, typecheck, test, build and a dependency-audit job, and a `production.yml` that wrote `VITE_API_BASE_URL` onto the DigitalOcean App Platform app with `doctl apps spec get` + `jq` and let App Platform build `main`. The live app called `https://verify-gh-card-qviy2.ondigitalocean.app/graphql` (its own host) because the API address never reached the build.

User statements:

- "the envs are supposed to be added via the ci/cd".
- "we need to do like how we do when deploying to netlify, the ci creates the envs."
- "the fucking whole ci wrong and I didn't see that earlier, is that fucking how I write cis in my other projects?? you fucking deploy without building don't piss me off".

The user's own template, byte-identical in `compFlow/compflow-client-portal`, `compFlow/compflow` and `keks-admin-portal` (all authored by the user):

- `ci.yml`: on pull request and push to `[main, develop]`, one job `uses: ./.github/workflows/ci_reuseable.yml` (the file name is spelled that way).
- `ci_reuseable.yml`: checkout, setup-node `22` with yarn cache, `actions/cache` of `node_modules` and `~/.cache/yarn`, `yarn install --frozen-lockfile`, a commented-out Prettier step, `CI=false yarn build`, `yarn test --u`. Actions by tag (`@v4`), no permissions, concurrency, timeouts, lint or audit.
- `production.yml`: on push to `main`, job `ci` uses the reusable workflow; job `deploy-production` (`needs: ci`, `environment: production`) shows deployment information, checks out, sets up Node, installs, installs the deploy CLI, then "Create environment file" (`touch .env` and `echo "VITE_API_BASE_URL=${{ vars.PRODUCTION_API_BASE_URL }}" >> .env`), "Build Application" (`CI=false yarn build`) and deploys `dist/` (`netlify deploy --dir dist/ --prod` with `NETLIFY_PRODUCTION_SITE_ID`). The build that ships is built in that job, with the env file CI wrote.

Not the user's pattern (agent-written): `bora-admin-portal`, the current `livelycura-pharmacy-portal` and `livelycura-admin-portal` heads, `imperium-vault-guard`, and the build-job + artifact + deploy-job layout they share.

DigitalOcean adaptation (agent research, 2026-12-11): an App Platform static site only builds from a git source; nothing uploads a prebuilt bundle to it. To keep the free static tier and the app's address, the deploy job builds `dist/`, force-pushes it as the root of a `production-build` branch (`git init` inside `dist`, so no `package.json` lands there and App Platform runs no Node build), then runs `doctl apps create-deployment <app id> --wait`. The app's source becomes `production-build` with Autodeploy off, no build command, no output directory, catchall `index.html`, and no environment variables. Spaces ($5/month, 404 on deep links, new host) and a container service (from $5/month) were rejected.

State when recorded (uncommitted in the app repo): `ci.yml` and `ci_reuseable.yml` are byte-identical to compflow's; `production.yml` is compflow's with the Netlify CLI step replaced by `digitalocean/action-doctl@v2`, the deploy step replaced by the branch push and `doctl apps create-deployment`, `permissions: contents: write` on the deploy job for the push, and `actions/setup-node@v4` instead of `@v3` (actionlint: the v3 runtime is no longer supported). Secrets `DIGITALOCEAN_ACCESS_TOKEN` and `DIGITALOCEAN_PRODUCTION_APP_ID`, variable `PRODUCTION_API_BASE_URL`. The agent's `reusable.yml`, audit job and `scripts/auditDependencies.mjs` were removed. actionlint clean; the deploy job's env, build, test and branch steps were rehearsed locally (API URL baked into the bundle, 27 tests passed, branch root has `index.html` and no `package.json`). Not yet run on GitHub or DigitalOcean.
