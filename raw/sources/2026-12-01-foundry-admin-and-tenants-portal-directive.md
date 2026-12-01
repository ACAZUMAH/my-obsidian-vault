# Foundry Admin And Tenants Portal Directive

- Date: 2026-12-01
- Source: Direct user instruction and answers in Claude Code
- Workspace: `/Users/acazumah/Documents/Foundry`

## User Instruction

> okay now we have foundry admin and tenants, the admin is for me to use to create users, orgs and roles plus permissions for my self right, and the tenant is where the tenants for eg imperium company will use as their management systems, so let's start those two,

## Answers To Agent Questions

- Folder names: the user had created `Foundary-admin-portal` and `foundary-tenants-portal`; chose "Rename to Foundry-… (Recommended)" — now `Foundry-admin-portal` and `Foundry-tenants-portal`. A separate empty `imperium` folder also exists.
- Scope: "Backend + both app foundations (Recommended)": platform admins (platform roles and permissions), organizations, users, tenant staff (employees with organization roles and permissions), login for both apps, then both React apps with working login and app shell, no business screens.
- First platform admin: "One-off script (Recommended)": a script run once against a database gives an existing user the platform super-admin role; not a migration.
- References: "Admin portal + SERLP portal (Recommended)": Foundry admin mirrors `livelycura-admin-portal`; the tenants portal mirrors `livelycura-pharmacy-portal` (SERLP).

## Evidence Boundary

Establishes the platform's app topology (a platform-owner admin console and one shared multi-tenant management portal) and the scope of the first pass. Implementation details belong in the project pages.
