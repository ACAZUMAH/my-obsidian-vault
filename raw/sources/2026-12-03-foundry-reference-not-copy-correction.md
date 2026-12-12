# Foundry Runtime: Reference, Not Copy And Paste (Third Repeat)

- Date: 2026-12-03
- Source: Direct user correction in Claude Code, during the Foundry portal runtime rework
- Workspace: `/Users/acazumah/Documents/Foundry`
- Follows: `raw/sources/2026-12-03-foundry-portal-runtime-decisions.md`

## Context

After the user's runtime correction, the agent treated the LivelyCura pharmacy portal as a template rather than a reference:

- It wrote into both Foundry portals' `AGENTS.md` that the session runtime "is being rebuilt in the LivelyCura pharmacy portal's shape" and that "where they differ from the pharmacy portal, the pharmacy portal wins".
- It framed the runtime decisions as copying the pharmacy portal's file names (`useAuthentication`, `src/redux/<slice>/index.ts`) into both portals.
- In rework step 2 it justified removing a guard and adding an `index.ts` by matching the pharmacy portal's files, and it described step 3 as bringing over "the pharmacy portal's `useProfileRecheck`".
- It then asked the user whether Foundry admin should keep the LivelyCura admin portal's names or take the pharmacy portal's names.

## User Correction

> wtf, how many times do you want to tell you reference rather than coping and pasting?

## Prior Instances

- 2026-11-24, Altin UI and the SERLP redesign: "use it as a reference not copy everything from there and paste".
- 2026-12-02, Foundry UI: the user's projects are references for structure and method, never copy and paste.

## Evidence Boundary

Establishes that the "reference, never copy and paste" rule applies to code, file names and runtime structure as much as to UI, across projects. A reference project shows the user's method; the new project's code and names are written for the new project. It does not reverse the runtime correction or the adopted decisions (a `SystemProvider`, state-only slices, refresh on 401, a reuse grace window, telling the user about a lost organization); it corrects how they are applied.
