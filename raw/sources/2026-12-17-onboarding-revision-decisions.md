# Onboarding And Tenants Revision: Decisions

- Date: 2026-12-17
- Source: The user's answers to four questions in a Claude Code session, after the agent drafted the revision plan (local file `/Users/acazumah/Documents/Foundry/onboarding-and-tenants-revision-plan.md`)
- Follows: `raw/sources/2026-12-17-customer-onboarding-and-tenants-revision.md`

## The User's Answers (Verbatim Option Labels)

1. "KYC: which customer details should the portal's verification collect (on top of today's documents and status)?" — "Old fields + ID number (Recommended)": photo, phone, date of birth, address, ID type and ID number, next of kin (name, relationship, phone), proof of address, comments.
2. "Removing the media library breaks how category and product photos are chosen today ... How should staff add catalogue photos instead?" — "Upload in the form (Recommended)": each category and product form gets its own Upload photo; the backend's upload stays, the Media screen and its code go.
3. "The sidebar group becomes CRM with Customers inside. What else belongs under CRM?" — "Customers, enquiries, appointments, storage (Recommended)": as the backend's crm module; Deliveries and Catalog stay their own groups.
4. "Billing and orders need a way to take payment. How should customers pay invoices and orders?" — "Staff record payments (Recommended)": bank transfer or in person, staff record each payment against the invoice, no card data anywhere, a card gateway later.
