---
type: source
status: active
created: 2026-12-20
updated: 2026-12-20
tags: [foundry, admin, hrm, permissions, decision]
sources:
  - ../../raw/sources/2026-12-20-foundry-admin-organization-roles-and-staff.md
confidence: high
---

# Foundry Admin Organization Roles And Staff

## Source

- Raw file: [2026-12-20-foundry-admin-organization-roles-and-staff.md](../../raw/sources/2026-12-20-foundry-admin-organization-roles-and-staff.md)
- Date: 2026-12-20
- Author: User (directives)
- Ingested: 2026-12-20

## Core Claims

- Foundry admin manages an organization's staff on the organization's own page: a platform admin creates the organization's roles (from the organization permission catalog) and gives them to staff added by email and name.
- Viewing roles and staff needs `organizations.read`; changing them needs a separate platform key, `organizations.staff`, because it grants access to a tenant's data.

## Useful Details

- The Owner role and the owner are locked. Removing staff switches the employee off; adding the same email again restores them with the new roles.
- No invitation email is sent; a new staff member sets a password with "Forgot password" in the tenants portal.
- Switching a role off ends its holders' permissions on their next request; someone left with no switched-on role cannot open the tenants portal and shows "No access" in the admin.

## Connections

- [[../projects/foundry-backend|Foundry Backend]]
- [[../projects/foundry-admin-portal|Foundry Admin Portal]]

## Contradictions Or Tensions

- Saving a staff member's roles replaces the whole set, so a switched-off role they held is dropped and is not restored when the role is switched on again.

## Open Questions

- Whether staff should get an invitation email instead of using "Forgot password".
