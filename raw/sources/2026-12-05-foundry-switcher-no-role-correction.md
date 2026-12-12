# Foundry Tenants Portal: No Role In The Organization Switcher

- Date: 2026-12-05
- Source: Direct user message in Claude Code, during the tenants switcher rework
- Workspace: `/Users/acazumah/Documents/Foundry`
- Follows: `raw/sources/2026-12-05-foundry-page-width-and-switcher-correction.md`

## User Message

> I don't fucking want no role at the org switcher, what makes you think it's sensible to put there

## Context

- The approved tenants mock (`design-inspo/tenants-mock.html`, 2026-12-02) showed a role line ("Owner") under the organization's name in the sidebar switcher, and each menu row showed the user's role there.
- During the 2026-12-05 rework the agent put the role line back under the name because the mock had it. The user then removed it from the switcher's button in the code themselves, and sent this message.

## What It Establishes

1. The tenants portal's organization switcher shows no role: not under the active organization's name and not on the menu's rows. It shows the monogram tile and the name.
2. A detail in an approved mock is not a reason to keep or restore it once the user has removed it or objects to it.

## Evidence Boundary

Covers the organization switcher only. The Overview page's "Your access" card, which lists the user's roles and permissions in the organization, is not addressed.
