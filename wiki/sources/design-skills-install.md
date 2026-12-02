---
type: source
status: active
created: 2026-12-02
updated: 2026-12-02
tags: [tooling, skills, design, claude-code]
sources:
  - ../../raw/sources/2026-12-02-design-skills-install-directive.md
confidence: high
---

# Design Skills Install

## Source

- Raw file: [2026-12-02-design-skills-install-directive.md](../../raw/sources/2026-12-02-design-skills-install-directive.md)
- Date: 2026-12-02
- Author: User (instruction)
- Ingested: 2026-12-02

## Core Claims

- `frontend-design` (Anthropic) and `ui-ux-pro-max` (uupm.cc) are global Claude Code skills for all existing and future projects (`~/.claude/skills`).
- Impeccable (impeccable.style) is installed only for the Foundry projects (project scope), with its design-check hooks ON (user choice, same day).

## Useful Details

- UI UX Pro Max: only the core skill (v2.15.0) was installed, not the plugin's six extra skills.
- Impeccable: its engine binary lives in `~/.impeccable/bin/`. Each Foundry project also has five `impeccable-*` subagents. The design checks are on in every Foundry project:
  - `.claude/settings.local.json` runs the Impeccable hook on SessionStart, after Edit/Write on UI files, and as a deep pass on Stop.
  - `.impeccable/config.json` holds the shared config.
  - Check with `npx impeccable hooks status`, turn off with `npx impeccable hooks off`, refresh with `npx impeccable update`.

## Connections

- [[../syntheses/software-development-operating-manual|Software Development Operating Manual]]
- [[foundry-own-ui-design-directive|Foundry Own UI Design Directive]]

## Contradictions Or Tensions

- None.

## Open Questions

- None.
