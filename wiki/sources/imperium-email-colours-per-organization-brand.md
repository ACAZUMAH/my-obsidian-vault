---
type: source
status: active
created: 2026-12-20
updated: 2026-12-20
tags: [foundry, imperium, decision, email, branding, multi-tenant]
sources:
  - ../../raw/sources/2026-12-20-imperium-email-colours-per-organization-brand.md
confidence: high
---

# Imperium Email Colours Per-Organization Brand

## Source

- Raw file: [2026-12-20-imperium-email-colours-per-organization-brand.md](../../raw/sources/2026-12-20-imperium-email-colours-per-organization-brand.md)
- Date: 2026-12-20
- Author: User (directive and design choice)
- Ingested: 2026-12-20

## Core Claims

- Imperium's emails are drawn in Imperium's colours, but through a per-organization email brand, not colours hard-coded in the shared templates: the user chose this over "Imperium for everyone", keeping "Platform code never names a tenant".
- Each organization sets its own email colours (header, header text, accent, background) from the tenants portal Overview; unset colours are neutral, so other tenants' mail is unaffected.
- Imperium's palette for email: header #0b0d11, header text #eee6d6, accent (gold) #c6a26a; background #0b0d11 or the ivory #ede5d3.

## Useful Details

- Backend: `emailThemeOf({ brand })` turns `Organization.emailBrand` into an `EmailTheme`; text left unset on the band and the button's label are dark or light by WCAG contrast; the sender's name takes the accent only at 3:1 against the band. `EmailLayout` puts the theme into React Email's Tailwind config, so `EmailAction` and the band follow it without their own props. The card stays white and a code's box pale whatever the page colour.
- Sign-in codes for an organization's apps carry the brand through `AppBranding.emailBrand`; Foundry's own emails (platform apps, the new website request alert to staff) stay neutral.
- Tenants portal: Mantine's `ColorInput` keeps its own value, so each colour field is held with `useController`; React Email's Tailwind inlines colours as `rgb()`, which tests assert.

## Connections

- [[../projects/foundry-backend|Foundry Backend]]
- [[../projects/foundry-tenants-portal|Foundry Tenants Portal]]
- [[../projects/imperium-vault-guard|Imperium Vault Guard]]
- [[imperium-react-email-status-notifications-correction|Imperium React Email, Status Notifications And Business Removal]]

## Contradictions Or Tensions

- Supersedes the earlier layout note that emails carry no tenant's colours: they now carry the sending organization's own, chosen by it, still with no tenant named in platform code.

## Open Questions

- Imperium's colours are not yet saved in any environment; staff enter them in the Email brand card (or an agent does on the user's word).
- `getEmailFrom` still hard-codes an Imperium sending address for every organization, a separate tenant-naming issue.
