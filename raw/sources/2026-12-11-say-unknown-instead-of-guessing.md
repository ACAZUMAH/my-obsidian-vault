# Say "I don't know" instead of presenting guesses as facts

Date: 2026-12-11
Source: the user's correction in a Claude Code session.

User statement (verbatim): "all you sending me is foolish and doesn't make sense. the ghana card project doesn't fucking have an issue and auto deploy is off for all of them I am not dumb if you don't know why just say that"

Context: the admin portal on DigitalOcean kept showing "Portal configuration error". The agent could see only the served files and the GitHub branches, not the DigitalOcean app settings, yet it gave three successive explanations of the DigitalOcean configuration as fact: switch the source to `production-build`, set `VITE_*` variables in DigitalOcean, then switch the source back to `production-build`. It also told the user the Ghana Card app was misconfigured, though that app works.

Rule: when the cause sits in a system the agent cannot see, say plainly that it does not know why, state only what it verified, and name the one place the user can look to settle it. Do not reverse a stated position without new evidence, and do not call a working setup broken.

Verified facts at the time: the admin portal's `production-build` branch held a correctly configured bundle (`index-D5xiWa2E.js`, pushed 16:12 UTC); the live site served an older bundle with no configuration (`index-Cfh977vp.js`); the app's live deployment was a 4:24 PM rollback to deployment `860a55c2`. Why DigitalOcean served the older bundle was not known.
