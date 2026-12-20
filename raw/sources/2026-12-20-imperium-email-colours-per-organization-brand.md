# Imperium Email Colours Through A Per-Organization Email Brand

- Date: 2026-12-20
- Author: User (directive and a design choice, in chat to Claude Code)
- Context: the backend's React Email templates were shared by every organization and drawn in neutral ink and grey; their layout's own comment said it carried no tenant's colours, and the backend's rule is "Platform code never names a tenant".

## The user's words

> the email use the imperium colors to do the design, for the email templates

The agent asked how Imperium's colours (black #0b0d11, ivory #eee6d6, gold #c6a26a) should reach templates shared by every organization, with two options: a per-organization brand that each organization sets, or Imperium's palette hard-coded for everyone (quicker, but every tenant's mail, LivelyCura's included, in Imperium's colours, against the tenant rule). The user chose:

> Per-organization brand (Recommended)

That option read: each organization stores its email colours (band, text, accent) on its record; the layout reads them and stays neutral when unset; Imperium gets black, ivory and gold; set from the tenants portal Overview (a Brand card).

## What was done in response (same session, uncommitted)

- Foundry-Backend (on `feat/shipment-tracking-email`): `Organization.emailBrand` (header, header text, accent and background colours, each #rrggbb), saved through `updateOrganizationProfile`; `emailThemeOf` works the email's colours out from it, with dark or light text chosen by WCAG contrast and neutral fallbacks; `EmailLayout` feeds the theme to Tailwind, so the band, the sender's name, the button and the page take the organization's colours. Shipment, notice, portal invitation and sign-in code emails pass it; Foundry's own emails stay neutral.
- Foundry-tenants-portal (new branch `feat/organization-email-brand` from develop): an Email brand card on the Overview with four colour inputs.
- Imperium's values to enter in that card: header #0b0d11, header text #eee6d6, accent #c6a26a, and a background of #0b0d11 (the portal's black field) or #ede5d3 (its ivory plates). Both were rendered and viewed; nothing was saved to any database.
