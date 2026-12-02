# LivelyCura: PostHog moves to one Production and one Staging project (decided 2026-12-02)

- Date: 2026-12-02
- Author: the product owner, in a LivelyCura Claude Code session
- Recorded from: the owner's own messages (verbatim below), with what the session found and built
- Scope: every LivelyCura app, portal, the SERLP website and the backend (12 repos)
- Status when recorded: code changes made on branch `feature/posthog-unification` (cut from `develop`) in all 12 repos; not committed; key settings in GitHub, EAS and DigitalOcean still to be done by the owner

## The owner's request (verbatim)

- "we want to unify the posthog projects into a single one or a few not more than three. we created projects for every single app and portal but it's becoming difficult to manage, because anytime we add a new project we forced to add new project on posthog and we don't want it that way, plan on how we can do unification and be able to identify issues from each app, and places users visits to track all that"

## What the session found and proposed

- PostHog's pay-as-you-go plan allows 6 projects per organization; LivelyCura had exactly 6 (CHECK CITY, CUSTOMER, DISPATCH, INTERNAL, LOOP, SERLP), so a 7th app (Red and Hot) would have needed the paid Boost add-on. Billing is per event across the organization, so merging projects does not change cost.
- 11 front-end apps already tagged every event with `app_name`, `platform` and `environment` through `register()`; the backend tagged its own captures with `app_name: "backend"`.
- Gap: `posthog.reset()` on logout clears everything set with `register()` (checked in posthog-js and posthog-react-native source), so events after a logout lost their app tag.
- Gap: the admin and pharmacy portal staging builds read the same `POSTHOG_KEY` secret as production builds.
- Proposal: one Production project and one Staging project; apps told apart by `app_name`; a third project only if a client ever needs PostHog access limited to their own app's data.

## The owner's decision (verbatim)

- "I have deleted the others, but the deletion is scheduled, and I have change two of the projects to staging and production, and we need a way to differenciate the production posthog from the staging one, create a new branches from develops of all the projects and start"

## How the session applied it

- App tags moved from `register()` to a `before_send` hook in all 11 apps and the backend, so they are on every event, including after a logout and on crashes PostHog catches by itself.
- Web staging builds read `POSTHOG_STAGING_KEY`, production builds read `POSTHOG_PRODUCTION_KEY` (admin portal, customer portal, pharmacy portal, SERLP website).
- Mobile apps need no code change: every EAS build and update job already runs under `environment: preview` or `environment: production`, so `EXPO_PUBLIC_POSTHOG_API_KEY` set per EAS environment picks the project.
- The backend deploys to DigitalOcean App Platform; each app (staging, production) gets its own `POSTHOG_API_KEY`.
- Tracked on the HQ board as `tasks/analytics-posthog-one-project.md`.
