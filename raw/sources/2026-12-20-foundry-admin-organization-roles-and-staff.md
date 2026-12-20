# Foundry Admin: Organization Roles And Staff

- Date: 2026-12-20
- Author: User (directives in chat to Claude Code)

## The user's words

> 1. we supposed to be able to add staff to an org on the admin portal just there, so work on that. 2. I handle the second one my self

Asked how staff should get access, the user answered:

> I should be able to create a role for the org and assign to the staff to on the admin

## What was built (same session, uncommitted at capture)

- Backend `feat/organization-staff`: `getOrganizationRoles`, `createOrganizationRole`, `updateOrganizationRole` (name, description, permissions, switch off or on), `getOrganizationStaff`, `addOrganizationStaff`, `updateOrganizationStaffRoles`, `removeOrganizationStaff`. Reads need platform `organizations.read`; changes need a new platform key `organizations.staff`.
- Foundry admin `feat/organization-staff`: Roles and Staff cards on an organization's page and tabs in its slide-over; the platform role permission editor moved to shared components for reuse.
- Agent decisions: Owner is never assignable and the owner never changes; removal switches the employee off and re-adding restores it; nothing is emailed, so new staff set a password with "Forgot password" in the tenants portal; staff whose roles are all switched off show "No access".
