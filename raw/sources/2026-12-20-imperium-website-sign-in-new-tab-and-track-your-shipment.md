# Imperium Website: Sign In In A New Tab, Track Your Shipment For Google

- Date: 2026-12-20
- Author: User (directives in chat to Claude Code, one with a Google results screenshot)

## The user's words

> tapping the sign on the site should open a new tab

> can we let the tack you shipment also appear under login when a user search on google

The screenshot showed Google's result for "imperium vault guard": the site with sitelinks Login ("Keep me signed in. Login Register. Address: 7th floor, 3 Shortlands …", the old prototype's login page), How withdrawing works, Complaints procedure, Imperium, Cookie notice and Dealer's Notice.

## What was found and done (same session)

- Sign in (header, phone menu, client account and verification page actions) now opens the customer portal in a new tab, with a visually hidden ", opens in a new tab" in its accessible name; other portal links open in the same tab. Committed and pushed as 600a302 on the website's `feat/sign-in-logo-no-business`, after that branch's first pull request had been merged.
- Google chooses sitelinks itself; no markup or Search Console setting forces one (Search Console's sitelink demotion was removed in 2016). `/login` already 301s to the portal's sign-in, so the Login sitelink changes or drops after Google recrawls it.
- The live server returns the same shell for every path (title "Imperium Vault Guard", no heading, no description); the page's own title arrives only after JavaScript runs. The `ssr/` crawler package exists, but no edge routing sends bots to it.
- To make the tracking page a strong sitelink candidate, its title, heading, description, lookup labels and the links to it were renamed from "Track a delivery" to "Track your shipment" (the user's words and the portal's term), on a new branch `feat/track-your-shipment` cut from the branch above; uncommitted at capture.
