# C.E.Q.A Call Center: this-period-vs-last area chart back, at the bottom of the dashboard (2026-11-28)

- Date: 2026-11-28
- Author: the user, in a C.E.Q.A Claude Code session
- Recorded from: the user's message (quoted verbatim below), the change built from it, and browser checks against the user's local dev server and live API
- Repository: `call-center-web-app`, `src/dashboard`
- Status when recorded: built and verified in the browser; not committed

## The user's words (verbatim)

> now let's show the area chat at the bottom

Asked right after the dashboard was cut to the six cards the user named. "Area chat" means the this-period-vs-last area chart that the cut had removed.

## What was built

- The comparison chart from commit 200fc16 is back, unchanged in behaviour: a running total drawn as an area (or per-bucket bars from its toggle), last period as a dashed line, a Now marker, legend totals, the pace sentence and the best bucket. Its last-period query came back with it.
- It is one full-width card in the last row of the bento grid at every size: wide screens are key figures, then breakdowns, then the chart; tablets and phones end with it too.
- If the breakdown query fails, its error message now fills all of the breakdown rows (`grid-row: payment-start / split-end`). That keeps the gap above the chart at one normal gap instead of two or three.
- Checked in the browser at 1440, 819 and 375 px wide: right order, no sideways scroll, area and bars both render, toggle targets 44 px on phones, no console errors after a clean reload. An independent review with adversarial verification found no defect introduced by the change.

## Noticed in passing

- Console errors seen while the dev server hot-reloaded a dashboard edit (hook order, `hasValue`) are hot-reload leftovers, not app errors. Confirm on a clean reload, and note that the browser console filter matches a plain substring, not a regex.
