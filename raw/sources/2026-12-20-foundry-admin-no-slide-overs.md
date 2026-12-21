# Foundry Admin: No Slide-Overs, Records On Full Pages

- Date: 2026-12-20
- Author: User (directive in chat to Claude Code)

## The user's words

> remove the drawers away make them a full view page

## Context

Foundry admin's Organizations, Users and Roles registers opened a record in a slide-over drawer (`?selected=`, tabs in `?tab=`), with "Open full page" in the row menu. The directive replaces the drawers: every register opens the record on its own page (`/organizations/:id`, `/users/:id`, `/roles/:id`).

## What was built (2026-12-20/21, on `feat/organization-staff`, uncommitted at capture)

- Row click, name link and the row menu's "View details" open the record page. The menu's edit items ("Edit settings", "Edit platform roles", "Edit details", "Edit permissions") open the page with that editor open, gated by the same permission as the editor.
- In-app opens carry history state (`from`: the register's path and query), so the page's back link returns to the register with its filters and page.
- The drawer components, tab hooks, `?selected=`/`?tab=` keys and drawer tokens were deleted. The phone navigation drawer stays.
