---
type: source
status: active
created: 2026-12-02
updated: 2026-12-02
tags: [correction, communication, ci, github-actions]
sources:
  - ../../raw/sources/2026-12-02-owner-reports-are-facts-correction.md
source_date: 2026-12-02
ingested: 2026-12-02
confidence: high
---

# Owner Reports Are Facts Correction

## Source

- Raw file: [Owner reports are facts](../../raw/sources/2026-12-02-owner-reports-are-facts-correction.md)
- Date: 2026-12-02
- Author: The owner (verbatim correction), with the session's account of the cause
- Ingested: 2026-12-02

## Core Claims

- When the owner reports something they saw (CI didn't start, a screen is broken), that report is the fact. The agent finds the cause; it never answers "I can't see it" or lists ruled-out causes in a way that questions the report.
- For CI or deploys that didn't run, check GitHub's public status page (`https://www.githubstatus.com/api/v2/incidents.json`) first; it needs no login. Then check repository causes (merge conflicts, triggers, skip words).
- Ask the owner for access only when nothing reachable explains it, and say it without doubting what they saw.

## Useful Details

- The case: serlp-mobile pull request #119 on 2026-12-02 got no CI run because of GitHub's "Incident with Webhooks and Actions" (critical, from 16:26 UTC; Actions in major outage and processing paused).

## Connections

- General working preference recorded in [[../syntheses/personal-operating-manual|Personal Operating Manual]].
- Related CI notes: [[livelycura-serlp-mobile-portal-parity|LivelyCura SERLP Mobile Portal Parity]] is unrelated; the serlp-mobile CI runs on Node 22 (see [[../projects/serlp-mobile|SERLP Mobile]]).

## Contradictions Or Tensions

- None.

## Open Questions

- None.
