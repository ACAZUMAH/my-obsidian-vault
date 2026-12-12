---
type: source
status: active
created: 2026-12-02
updated: 2026-12-05
tags: [foundry, ui, design, reference-projects]
sources:
  - ../../raw/sources/2026-12-02-foundry-own-ui-design-directive.md
  - ../../raw/sources/2026-12-05-foundry-page-width-and-switcher-correction.md
  - ../../raw/sources/2026-12-05-foundry-switcher-no-role-correction.md
confidence: high
---

# Foundry Own UI Design Directive

## Source

- Raw file: [2026-12-02-foundry-own-ui-design-directive.md](../../raw/sources/2026-12-02-foundry-own-ui-design-directive.md)
- Raw file: [2026-12-05-foundry-page-width-and-switcher-correction.md](../../raw/sources/2026-12-05-foundry-page-width-and-switcher-correction.md)
- Raw file: [2026-12-05-foundry-switcher-no-role-correction.md](../../raw/sources/2026-12-05-foundry-switcher-no-role-correction.md)
- Date: 2026-12-02
- Author: User (instruction)
- Ingested: 2026-12-02

## Core Claims

- Foundry gets its own UI: its own design, style, colors and layout. Nothing visual is copied from LivelyCura.
- The user's existing projects stay references for structure, naming, flows and method. "Reference" never means copy and paste.
- **Chosen direction (same day, picked from a visual gallery):** Dribbble shot no. 1, "Mate" by Shakuro: charcoal sidebar, light content, crisp dense table, initials avatars, filter chips, slide-over detail, colour only for status. The other gallery shots and Pinterest references are inspiration. The look is Foundry's own, not a copy of the shot.
- **Rejected, same day:** Cast (Hallmark's Formwork theme), chosen from text descriptions and ASCII previews. Once building started, the user rejected it ("what stupid ass ui is that"). Lesson: show real visual references (Pinterest, Dribbble and similar) and agree the look before spending tokens on a build. Never pick an identity from text mockups alone. The rejected spec, kept for the record:
  - warm concrete-grey paper and near-black ink;
  - Oswald 700 capital headings over Archivo body text;
  - radius 0, hard offset shadows in ink;
  - one safety-orange signal, used only for the primary action, the current selection and the focus ring.

- **Page width cap (user correction, 2026-12-05).** "when I said widen the side of the pages it doesn't mean do it on every screen sizes. the size on macbook is okay and that size should restrict for wider screens." Content stays fluid up to the width it has on the user's 14" MacBook Pro (1512px viewport), then is capped and centred, so an ultrawide display shows the MacBook layout rather than stretched cards and tables.
- **Tenants switcher rejected as built (same day).** "the org switcher at the side bar of the tenants portal is not nice rework it."
- **No role in the switcher (same day).** "I don't fucking want no role at the org switcher, what makes you think it's sensible to put there." The switcher shows the monogram tile and the organization's name only, on its button and on its menu rows. The agent had restored the role line because the approved mock showed it; a mock detail the user objects to is dropped, not defended.

## Useful Details

- Given when the Foundry admin screens started. At that point the admin and tenants portal foundations carried a placeholder theme, built while mirroring the LivelyCura portals' patterns.
- This repeats the 2026-11-24 Altin correction about SERLP ("use it as a reference not copy everything from there and paste"). It is now a general rule for reference projects.

## Connections

- [[../projects/foundry-admin-portal|Foundry Admin Portal]]
- [[../projects/foundry-tenants-portal|Foundry Tenants Portal]]
- [[../syntheses/software-development-operating-manual|Software Development Operating Manual]]
- [[altin-ui-serlp-reference-correction|Altin UI Uses the SERLP Redesign as a Reference]]

## Contradictions Or Tensions

- The rule that Foundry mirrors LivelyCura ([[foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]]) covers code structure, naming and flows only, not visual design.

## Open Questions

- None.
