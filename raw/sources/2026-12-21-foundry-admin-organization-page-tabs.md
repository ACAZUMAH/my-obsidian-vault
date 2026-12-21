# Foundry Admin: Organization Page In Tabs

- Date: 2026-12-21
- Author: User (directive in chat to Claude Code)

## The user's words

> the org view put them in tabs I don't like how everything is displayed out like that

## Context

After the slide-overs were removed (2026-12-20), the organization's full page stacked every card at once: Overview, Settings, Status, Apps, Roles and Staff. The directive puts them in tabs.

## What was built (2026-12-21, on `feat/organization-staff`, uncommitted at capture)

- Underline tabs under the page header: Overview (facts, with Settings and Status for those who may update), Apps, Roles, Staff. One tab is mounted at a time.
- The tab lives in the URL (`?tab=apps`, `roles`, `staff`; the Overview left out) and replaces the history entry, so Back returns to the register.
- Choosing another tab closes an open editor and drops the editor a row menu asked for.
- The user and role pages keep their cards; the directive named only the organization page.
