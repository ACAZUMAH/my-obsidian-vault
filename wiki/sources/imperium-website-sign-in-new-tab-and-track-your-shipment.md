---
type: source
status: active
created: 2026-12-20
updated: 2026-12-20
tags: [imperium, website, seo, decision, accessibility]
sources:
  - ../../raw/sources/2026-12-20-imperium-website-sign-in-new-tab-and-track-your-shipment.md
confidence: high
---

# Imperium Website Sign In New Tab And Track Your Shipment

## Source

- Raw file: [2026-12-20-imperium-website-sign-in-new-tab-and-track-your-shipment.md](../../raw/sources/2026-12-20-imperium-website-sign-in-new-tab-and-track-your-shipment.md)
- Date: 2026-12-20
- Author: User (directives)
- Ingested: 2026-12-20

## Core Claims

- Sign in on the Imperium website opens the customer portal in a new tab, so the site stays open behind it; screen readers hear ", opens in a new tab". Other portal links stay in the same tab.
- The user wants the tracking page to show among the site's Google sitelinks (under Login). Sitelinks cannot be forced; the site makes the page a clear candidate by naming it as people search: "Track your shipment" in its title, heading, description and the links to it.

## Useful Details

- The live site serves an empty single-page shell to every request; titles and headings appear only after JavaScript runs, and the `ssr/` crawler package is not wired to bots. Serving it (or prerendering pages at build time) is the larger lever for search.
- After deploys, Search Console's URL inspection (request indexing for `/tracking`) and a sitemap resubmission speed up recrawling; that needs the user's account.
- The Login sitelink is the old prototype's page; `/login` already 301s to the portal's sign-in.

## Connections

- [[../projects/imperium-vault-guard|Imperium Vault Guard]]

## Contradictions Or Tensions

- The website calls tracked items deliveries in most prose; the tracking page itself now says shipment, matching the portal.

## Open Questions

- Whether to wire the SSR package to crawlers at the edge, or prerender at build, so search engines get each page's title without rendering.
