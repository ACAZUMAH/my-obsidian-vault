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
- Impeccable (impeccable.style) is installed only for the Foundry projects (project scope), without its design-check hooks.

## Useful Details

- UI UX Pro Max: only the core skill (v2.15.0) was installed, not the plugin's six extra skills.
- Impeccable: its engine binary lives in `~/.impeccable/bin/`. Each Foundry project also has five `impeccable-*` subagents. Turn the design checks on per project with `npx impeccable hooks on`; refresh with `npx impeccable update`.

## Connections

- [[../syntheses/software-development-operating-manual|Software Development Operating Manual]]
- [[foundry-own-ui-design-directive|Foundry Own UI Design Directive]]

## Contradictions Or Tensions

- None.

## Open Questions

- Whether to turn Impeccable's design-check hooks on in the Foundry UI projects.
