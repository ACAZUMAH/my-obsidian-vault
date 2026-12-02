---
type: source
status: active
created: 2026-12-02
updated: 2026-12-02
tags: [livelycura, serlp, posthog, analytics, error-tracking, decision]
sources:
  - ../../raw/sources/2026-12-02-livelycura-posthog-one-project.md
source_date: 2026-12-02
ingested: 2026-12-02
confidence: high
---

# LivelyCura PostHog One Project

## Source

- Raw file: [PostHog moves to one Production and one Staging project](../../raw/sources/2026-12-02-livelycura-posthog-one-project.md)
- Date: 2026-12-02
- Author: Product owner (verbatim request and decision), with the session's findings and applied changes
- Ingested: 2026-12-02

## Core Claims

- LivelyCura uses two PostHog projects for every app, portal, the SERLP website and the backend: **Production** and **Staging**. The per-app projects (CHECK CITY, CUSTOMER, DISPATCH, INTERNAL, LOOP, SERLP) were renamed or scheduled for deletion by the owner on 2026-12-02.
- A new app never gets its own PostHog project. It picks a new, permanent `app_name` and uses the shared keys.
- Apps are told apart by tags on every event: `app_name` (`admin_portal`, `customer_portal`, `serlp_portal`, `serlp_website`, `customer_mobile`, `courier_mobile`, `loop_app`, `check_city_app`, `doordrop_app`, `red_and_hot_app`, `serlp_mobile`, `backend`), `platform` and `environment`. Existing names are never renamed (`loop_app` stays after the SERLP Team rename).
- The tags are added in a `before_send` hook, not with `register()`, because `posthog.reset()` on logout wipes registered properties.
- Live builds send to Production and staging/preview builds to Staging: web CI reads `POSTHOG_PRODUCTION_KEY` / `POSTHOG_STAGING_KEY`; mobile reads `EXPO_PUBLIC_POSTHOG_API_KEY` set per EAS environment; the backend reads `POSTHOG_API_KEY` set per DigitalOcean app.

## Useful Details

- Reason: PostHog's pay-as-you-go plan stops at 6 projects per organization and LivelyCura was at 6; billing is per event across the organization, so one shared project costs the same. One login serves every app, so one project also puts a person's errors and visits from every app (and the backend, which captures with the user id) on one timeline.
- A third project is only for a client who must see their own app's data in PostHog and nothing else; PostHog cannot hide one app's events from users inside a project.
- Errors per app: filter by `app_name`, auto-assign rules by `app_name`, alerts per assignee. Sister apps that share code (Check City, Red and Hot, Door Drop) group one bug into one issue, with a breakdown by app.
- Built on branch `feature/posthog-unification` in all 12 repos (not committed when recorded). Open follow-ups on the HQ board task `analytics-posthog-one-project`: key settings, PostHog project settings, source map uploads.

## Connections

- Applies to [[../projects/livelycura-backend|LivelyCura Backend]], [[../projects/livelycura-pharmacy-portal|LivelyCura Pharmacy Portal]], [[../projects/livelycura-admin-portal|LivelyCura Admin Portal]], [[../projects/livelycura-customer-portal|LivelyCura Customer Portal]], [[../projects/serlp|SERLP]], [[../projects/serlp-mobile|SERLP Mobile]], [[../projects/livelycura-customer-mobile|LivelyCura Customer Mobile]], [[../projects/livelycura-courier-mobile|LivelyCura Courier Mobile]], [[../projects/livelycura-loop-app|LivelyCura Loop App]], [[../projects/livelycura-check-city-app|LivelyCura Check City App]] and [[../projects/livelycura-red-and-hot-app|LivelyCura Red And Hot App]].
- One login across apps: [[livelycura-user-account-vs-employee|LivelyCura User Account Versus Employee Record]].
- `loop_app` keeps its name: [[livelycura-loop-renamed-serlp-team|LivelyCura Loop Renamed SERLP Team]].

## Contradictions Or Tensions

- PostHog's docs suggest separate projects for internal tools. The admin portal stays in the shared project because it sends errors only and is filtered by `app_name`.

## Open Questions

- Whether admin portal page views should be tracked (off on purpose today).
