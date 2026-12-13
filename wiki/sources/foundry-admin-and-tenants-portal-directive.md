---
type: source
status: active
created: 2026-12-01
updated: 2026-12-13
tags: [foundry, admin-portal, tenants-portal, permissions, multi-tenant]
sources:
  - ../../raw/sources/2026-12-01-foundry-admin-and-tenants-portal-directive.md
confidence: high
---

# Foundry Admin And Tenants Portal Directive

## Source

- Raw file: [2026-12-01-foundry-admin-and-tenants-portal-directive.md](../../raw/sources/2026-12-01-foundry-admin-and-tenants-portal-directive.md)
- Date: 2026-12-01
- Author: User (instruction and answers)
- Ingested: 2026-12-01

## Core Claims

- Foundry has two built-in apps. Foundry admin (`Foundry-admin-portal`) is the platform owner's console, where the owner creates users, organizations, roles and permissions. The tenants portal (`Foundry-tenants-portal`) is the one management system that every organization's staff use (for example the Imperium company).
- The tenants portal replaces the earlier idea of a shared "admin portal" for tenants.
- First pass scope: the backend for platform admins, organizations, users and tenant staff (employees with organization roles and permissions), login for both apps, and both React apps with working login and an app shell. No business screens.
- The first platform admin is bootstrapped by a one-off script that grants an existing or new user the platform super-admin role. It is not a migration.
- Reference apps: Foundry admin mirrors `livelycura-admin-portal`; the tenants portal mirrors `livelycura-pharmacy-portal` (SERLP).
- Separation, user choice "Keep separate": platform roles work only in Foundry admin. They never grant anything inside an organization and never open the tenants portal.

## Useful Details

- The user had created the folders `Foundary-admin-portal` and `foundary-tenants-portal` and chose to rename them `Foundry-…`.
- The marketing site (`imperium`) and the customer portal (`Imperium-customer-portal`) stay Imperium's registered tenant apps.

## Connections

- [[../projects/foundry-backend|Foundry Backend]]
- [[../projects/imperium-vault-guard|Imperium Vault Guard]]
- [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]]
- [[foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]]

## Contradictions Or Tensions

- Supersedes the topology in [[foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]]. That record has one built-in `ADMIN_PORTAL` shared by tenants. Now `ADMIN_PORTAL` belongs to the platform owner, and tenants share `TENANTS_PORTAL`.
- The one-off bootstrap script claim is superseded (user decision, 2026-12-13): the committed `scripts/grantPlatformSuperAdmin.ts` and its yarn commands are removed because nothing about granting access is committed; the first platform admin now comes only from the local, gitignored `scripts/admin_production/`. See [[foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]].

## Open Questions

- Production domains for the two built-in apps (production CORS refuses them until set).
- Invitation emails for new owners and staff (for now they set a password through password reset).
