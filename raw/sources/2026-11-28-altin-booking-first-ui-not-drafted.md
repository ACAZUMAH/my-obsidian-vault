# Altin Partner Mobile: the built booking-first UI rejected as not matching the drafts

- Date: 2026-11-28
- Author: the user, in an Altin Partner Mobile Claude Code session, after looking at the app on the iPhone 17 Pro simulator (production data)
- Repository: `altin-partner-mobile`, branch `feature/booking-first`, uncommitted work
- Repository records: the approved drafts `docs/proposals/booking-first/mockups.html` and `screens/*.png`; the plan `docs/proposals/booking-first/plan.md`

## The user's words (verbatim)

> I am looking at the ui and it doesn't look anyway like what we drafted why?? and also now that we have done this rearrangements the ui is still looking some way and not up to my standards. you know how I build uis and what I want because the vault has everything and we have ui updates of the apps at livelycura and still what you doing here is bullshit

## What had been built when the user said this

- Phase 0 navigation was done. Book, Money, More and every fleet tab still hosted the old screens (the three-step create-order form with latitude and longitude fields, row lists for Money and More, the dispatch and courier lists).
- The shipper Orders tab and the order page had been rebuilt with the drafted wording, but drawn with the app's pre-booking-first shared components. That meant uppercase muted section labels, a status badge with a dot and only four tones, dark filled avatars and call buttons, 24/800 titles, no shared large-title header with the organization line and round header buttons, and every legacy detail section left under the new order-page top.

## What the session's audit found (same day)

- The session had used the drafts for content and wording, not as the visual target. It never compared the device side by side with the PNGs before calling the work done.
- The drafts use values the app's theme does not have: 26/32 large title, 17/22 section headings, 15.5/21 row titles, 13/18 small text, 11 labels, weights capped at 700, info and neutral pill colours, and one stroke-outline icon set. `plan.md` claimed the drafts used the app's current tokens.
- The shared primitives encode the older look, so any rebuilt screen inherits it unless the primitives change first. The written tab-bar fade (`DESIGN.md`) is defined in code but never rendered.
- The drafts are light-only; no dark equivalent was specified.
