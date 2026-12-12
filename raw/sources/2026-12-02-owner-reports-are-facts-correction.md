# Owner reports are facts (correction, 2026-12-02)

- Date: 2026-12-02
- Author: the owner, in a LivelyCura Claude Code session
- Context: serlp-mobile pull request #119 (`fix/calendar-opens-on-today`) did not start CI. The owner said so; the session replied that it could not see GitHub Actions from the shell token or the browser pane, listed what it had ruled out, and asked the owner to sign in.

## The owner's messages (verbatim)

- "why did you push to a new branch, I created a pull request and it didn't trigger the fucking ci"
- "I fucking said it didn't trigger and you fucking saying you can't see are you trying to say I am lying or what"

## What the cause was

- GitHub's public status page (githubstatus.com, no login needed) showed an open critical incident, "Incident with Webhooks and Actions", from 2026-12-02 16:26 UTC, with Actions in major outage and Actions processing paused; the pull request was opened and merged at about 18:47-18:49 UTC, inside it.

## The lesson the session took

- What the owner reports seeing is the fact to start from. Find the cause with evidence that is reachable (for CI: the public GitHub status page first, then repository causes). Do not answer with what the agent cannot see, or with a list of ruled-out causes that reads as doubting the report.
