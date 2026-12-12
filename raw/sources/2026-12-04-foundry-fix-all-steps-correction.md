# Foundry Rework: Fix All Steps, Not Step By Step

- Date: 2026-12-04
- Source: Direct user message in Claude Code during the Foundry portal runtime rework
- Workspace: `/Users/acazumah/Documents/Foundry`
- Follows: `raw/sources/2026-12-03-foundry-portal-runtime-decisions.md` (the "Adopt all" answer)

## Context

The agent had finished rework step 4 (cross-tab follow) in both Foundry portals. It reported the step, said that steps 5 to 15 each still needed the user's go-ahead, and asked whether logout should keep dropping the tenants portal's active organization (the step-4 change made the slice's `reset` return the initial state).

## User Message

> I thought I fucking told you fix all of them why are still doing them step by step. one they logout the logout why do you want to keep their active org for. most users are always going to be in one org

## What It Establishes

1. The user's approval of the whole rework ("Adopt all", "fix everything") covered every remaining step. The agent must carry out steps 5 to 15 in one run, verifying each, without stopping to ask for a go-ahead between them.
2. Logout ends everything in the session, the active organization included. Keeping the organization across logout is unwanted; most users work in one organization anyway.

## Evidence Boundary

Establishes that an approved multi-step plan is executed whole, not paced by per-step approval, and the tenants logout decision. It does not remove the rule to explain and verify each change, and it does not approve work outside the rework's steps.
