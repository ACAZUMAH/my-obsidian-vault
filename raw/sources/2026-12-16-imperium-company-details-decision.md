# Imperium Website: Company Details Decision

- Date: 2026-12-16
- Source: The user's message in a Claude Code session, after the website footer's "Company details" block showed six "To be confirmed" rows
- Workspace: `/Users/acazumah/Documents/Foundry`
- Follows: `raw/sources/2026-12-12-foundry-hosting-storage-company-info.md` (the public contact details) and `raw/sources/2026-12-05-imperium-website-product-answers.md` (answer 3: no company fact confirmed)

## What Happened

The website's footer, About page and legal pages listed registered company name, company number, registered office, VAT number, HMRC anti-money laundering registration and FCA registration for safe custody services, each as a "To be confirmed" placeholder. The user said they had already given those details. The agent searched the vault, every Claude Code and Codex transcript for the workspace, and the repositories: only phone, email, address and opening hours had been given (2026-12-12), and those already showed from the company's Foundry profile. The user approved a Companies House lookup; the first page of a name search listed no company named Imperium Vault Guard, and the user stopped the lookup there.

The user then wrote (expletives omitted):

> the only details we have it what I i added for the org and what we can get from and what we have here https://imperiumvaultguard.netlify.app. I don't see other softwares displaying vat number, HMRC anti-money laundering registration and FCA registration for safe custody services on their website, also the number save to the org is [...] the same company number and Imperium Vault Guard is the [...] registered company name, and what is registered office like address or what

The live site at that address shows the Shortlands address, the contact email and phone, and an unnamed "Copyright © … All rights reserved" line: no company number, VAT number or registration.

## Decision

- The company name is Imperium Vault Guard (user statement).
- The website shows no VAT number, HMRC anti-money laundering registration or FCA safe custody registration (user decision).
- The only company data are what the user keeps in the company's Foundry profile and what the old live site shows (user statement).
- Implemented on `feat/catalog-categories` in `imperium-vault-gaurd`, uncommitted at capture: the company details (footer, About, legal pages) are the company name and the address from the profile. The label reads "Company name", because a registered company name was not found on Companies House.
- Not implemented: the user equated the organization's saved number with the company number. A UK company number is the Companies House registration number, not a phone number, so the phone was not shown as one, and the company number and registered office rows were removed rather than filled.

## Agent Notes (Not User Statements)

- A registered office is the official address on a company's Companies House record, where legal post is served; it can differ from the trading address.
- If the business is a UK limited company, the 2015 trading-disclosure regulations require its website to show the registered number and registered office; a VAT-registered business selling online is expected to show its VAT number under the Electronic Commerce Regulations 2002. The regulation wording was not re-checked in this session.

## Evidence Boundary

Confirms the company name and the website's company-details presentation. It confirms no registration, company number, registered office or VAT status.
