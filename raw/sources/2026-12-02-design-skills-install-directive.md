# Design Skills Install Directive

- Date: 2026-12-02
- Source: Direct user instruction in Claude Code (Foundry session)

## User Instruction

> install https://impeccable.style/, https://www.ui-skills.com/skills/anthropics/frontend-design, and https://uupm.cc/ make this, https://www.ui-skills.com/skills/anthropics/frontend-design and https://uupm.cc/ global in claude here across all projects and new ones to come and existing ones, but download https://impeccable.style/ for the projects in foundry

## What Was Installed

- `frontend-design` (Anthropic, from `anthropics/skills`): global, `~/.claude/skills/frontend-design` (SKILL.md and LICENSE only).
- `ui-ux-pro-max` (uupm.cc, `nextlevelbuilder/ui-ux-pro-max-skill` v2.15.0): global, `~/.claude/skills/ui-ux-pro-max`. Only the core skill: SKILL.md, CSV design data, and local Python search scripts with no network imports. The plugin's six extra skills (brand, slides, banner-design, design, design-system, ui-styling) were not installed.
- Impeccable (impeccable.style, `pbakaus/impeccable`, engine v0.1.34): project scope in the Foundry workspace root and in Foundry-Backend, Foundry-admin-portal, Foundry-tenants-portal, Imperium-customer-portal and imperium. Each got `.claude/skills/impeccable` and five `impeccable-*` subagents in `.claude/agents`. The engine binary is at `~/.impeccable/bin/`. Installed with `--no-hooks`, so its optional design-check hooks are off.

## Evidence Boundary

Records which design skills are available where. It does not record any design decision.
