# Imperium Vault Guard Platform Brief (Draft)

- Date: 2026-12-01
- Source: Direct user message in Claude Code, with an attached platform diagram
- Status: Draft brief, per the user ("this just a draft of what we going to be building")
- Workspace: `/Users/acazumah/Documents/Foundry`

## User Instruction

> this just a draft of what we going to be building for imperium vault guard right so read it and understand structure our obsidian vault and building plan and let's start with the backend and marketing site first

## Attached Diagram (transcribed)

- Badge: "One integrated platform". Title: "Imperium Vault Guard". Subtitle: "Shared backend · Database · Authentication · Business logic".
- Three applications: Public (Website and marketplace), Customer (Assets and payments), Admin (Business operations).
- Arrow down to "Core Business Backend": Authentication · Gold Trading · Vault Management · Custody · Billing · Payments · Notifications · Audit Logs.
- Arrow down to "Central Database and File Storage": Customers · Products · Assets · Vaults · Transactions · Documents.

## Decisions Given In Answer To Agent Questions (same session)

- Tenancy: Foundry-Backend is multi-tenant; records are scoped by organization, like LivelyCura. Imperium Vault Guard is the first organization.
- The public website and marketplace are a separate application from the customer portal.
- `Imperium-customer-portal` is rebuilt in place on the family stack; its brand assets and visual direction are kept, its Supabase data code is dropped.
- First market: United Kingdom, GBP.

## Brief (verbatim)

IMPERIUM VAULT GUARD

Project Overview

I have been hired to rebuild the digital platform and business management system for Imperium Vault Guard, a company that deals in gold and other precious valuables and provides secure vault and safe-deposit services to individuals and businesses.
The company operates two primary business divisions:

1. Gold & Precious Valuables Trading: Customers should be able to browse, purchase, and potentially sell gold and other valuable assets through the platform.
2. Secure Vault & Safe Deposit Services: Customers can deposit their gold, jewellery, diamonds, cash, documents, and other accepted valuables into the company's secure storage facilities and pay recurring monthly storage and security charges.

The objective is to develop a professional, modern, secure, scalable, and fully functional business platform that manages the entire customer lifecycle, from registration and purchasing to asset deposits, vault allocation, recurring payments, withdrawals, and account management.
Use these websites as design and functional references:

* https://www.goldvaulttrading.com
* https://goldvaults.gold
* https://imperiumvaultguard.com

Your Role
Act as a senior software architect, experienced full-stack engineer, product designer, and business systems analyst.
Do not approach this as a simple website redesign. Think of it as building an integrated gold trading and precious-assets custody management platform.
The system should have a polished public-facing website, a comprehensive customer portal, and a powerful administrative dashboard.

1. Understand the Existing Project First
Before writing or modifying code:

* Inspect the entire existing codebase.
* Understand the current frontend and backend architecture.
* Identify the existing frameworks, libraries, database, API structure, authentication mechanism, and deployment environment.
* Review existing pages, components, routes, models, and services.
* Identify reusable components and existing business logic.
* Identify incomplete features, technical debt, and architectural problems.
* Understand the company's existing branding and visual identity.

Do not unnecessarily replace existing technologies or rewrite working functionality.
Preserve the existing architecture where practical. Recommend architectural improvements where necessary.
Do not start implementing features until you understand how the existing application works.

2. Product Architecture
Organize the platform into three major applications.

A. Public Website
A professional marketing and e-commerce website where visitors can:

* Learn about Imperium Vault Guard.
* Explore the company's services.
* Browse gold and valuable products.
* View available vault storage services.
* Understand how deposits and withdrawals work.
* Request storage services.
* Contact the company.
* Book appointments.
* Create customer accounts.

B. Customer Portal
An authenticated dashboard where registered customers can:

* Manage their profiles.
* Purchase gold and other products.
* View their purchased assets.
* Request vault storage.
* Track deposited valuables.
* View assigned vaults and safe-deposit boxes.
* Monitor monthly storage charges.
* Pay outstanding invoices.
* Download receipts and storage certificates.
* Request withdrawals and asset releases.
* Track transactions and requests.
* Receive notifications.

C. Administrative Management System
A comprehensive internal dashboard for company management and authorized employees.
Administrators should manage:

* Customers.
* Gold products and inventory.
* Orders and sales.
* Deposits and stored assets.
* Vaults and safe-deposit boxes.
* Monthly storage subscriptions and billing.
* Payments and invoices.
* Withdrawals and releases.
* Asset verification.
* Employees and permissions.
* Reports and business analytics.
* System configuration.

3. Public Website
Create a premium financial-services website that communicates security, professionalism, trust, and exclusivity.

Homepage
Include:

* Premium hero section.
* Clear headline communicating secure gold and valuables storage.
* Primary CTA: Secure Your Vault.
* Secondary CTA: Explore Gold Collection.
* Overview of the company's services.
* Gold products showcase.
* Vault security and protection information.
* How the storage process works.
* Why customers should choose Imperium Vault Guard.
* Customer testimonials, when verified.
* FAQs.
* Contact information.
* Professional footer.

Company Pages
Create:

* About Us.
* Our Services.
* Gold Trading.
* Secure Vault Storage.
* Safe Deposit Boxes.
* Secure Delivery and Collection.
* Contact Us.
* Frequently Asked Questions.
* Terms and Conditions.
* Privacy Policy.

Gold Marketplace
Build a product catalogue supporting:

* Gold bars.
* Gold coins.
* Gold jewellery.
* Diamonds.
* Silver.
* Other approved valuables.

Each product should support:

* Product name.
* Description.
* Images.
* Category.
* Weight.
* Purity.
* Carat.
* Metal type.
* Manufacturer or refiner.
* Serial number where applicable.
* Price.
* Availability.
* Stock quantity.
* Product status.

Allow customers to search, filter, sort, and view product details.
Implement a shopping cart and checkout process.

4. Customer Authentication and Onboarding
Implement secure customer authentication.
Features:

* Customer registration.
* Login and logout.
* Email verification.
* Password reset.
* Profile management.
* Secure password storage.
* Session management.
* Multi-factor authentication where appropriate.

Customer Verification (KYC)
Because the platform handles valuable physical assets, implement a customer verification process.
Support:

* Full legal name.
* Date of birth.
* Residential address.
* Phone number.
* Email address.
* Government-issued identification.
* Identification document uploads.
* Proof of address.
* Verification status.
* Verification notes.
* Verification history.

Verification statuses:

* Not Started.
* Pending.
* Under Review.
* Verified.
* Rejected.
* Requires Additional Information.

Allow authorized administrators to review submitted documents and approve or reject verification requests.
Restrict sensitive financial and asset-related operations according to verification status and company policy.

5. Gold Trading and Sales Management
Implement a complete gold trading module.

Product Management
Administrators should be able to:

* Create products.
* Edit products.
* Delete or archive products.
* Upload product images.
* Manage product categories.
* Set prices.
* Manage stock.
* Track product serial numbers.
* Configure availability.
* Manage product specifications.

Pricing Management
Build a flexible pricing engine.
Support:

* Manual product pricing.
* Gold prices per gram.
* Gold prices per ounce.
* Different purity levels.
* Product-specific premiums.
* Configurable service charges.
* Currency configuration.

If live market prices are integrated, use a reliable external pricing provider and clearly display the last update time.
Never fabricate gold prices or present stale prices as live prices.

Orders and Checkout
Customers should be able to:

1. Browse products.
2. Select a product.
3. Choose quantity or weight where applicable.
4. Add items to their cart.
5. Review their order.
6. Complete checkout.
7. Make payment.
8. Receive an order confirmation.
9. Track their order.

Order statuses:

* Pending.
* Awaiting Payment.
* Paid.
* Processing.
* Ready for Collection.
* Dispatched.
* Completed.
* Cancelled.
* Refunded.

Administrators should have full order management capabilities.

6. Vault and Safe Deposit Management
This is one of the most important modules of the entire system.
Build a complete vault management solution.

Vault Management
Administrators should be able to create and manage physical vault facilities.
Each vault facility should have:

* Vault name.
* Vault reference.
* Location.
* Description.
* Security classification.
* Available storage capacity.
* Current occupancy.
* Operational status.

Support multiple vault facilities and locations.

Safe Deposit Box Management
Each facility should contain multiple safe-deposit boxes or storage compartments.
Each storage unit should have:

* Unique identification number.
* Vault facility.
* Storage type.
* Size or capacity.
* Storage fee.
* Availability status.
* Assigned customer.
* Assignment date.
* Contract duration.
* Current occupancy status.

Possible statuses:

* Available.
* Reserved.
* Occupied.
* Maintenance.
* Inactive.

Administrators should be able to allocate storage units to customers and manage their assignments.
Prevent double allocation of occupied storage units.

Customer Asset Deposits
Customers should be able to submit requests to deposit valuables.
Supported asset categories should include:

* Gold bars.
* Gold coins.
* Gold jewellery.
* Diamonds.
* Precious stones.
* Silver.
* Cash, where permitted.
* Important documents.
* Other approved valuables.

Each deposited asset should have a detailed record containing:

* Unique asset reference.
* Customer.
* Asset category.
* Asset description.
* Asset name.
* Quantity.
* Weight.
* Purity or carat.
* Estimated or declared value.
* Serial number, where applicable.
* Photographs.
* Supporting documentation.
* Date received.
* Verification status.
* Assigned vault.
* Assigned safe-deposit compartment.
* Deposit status.

Deposit Workflow
Implement the following workflow:

1. Customer submits a deposit request.
2. Customer provides asset information.
3. Customer uploads supporting photographs and documents.
4. Administrator reviews the request.
5. Customer is given instructions for physical delivery or appointment.
6. Authorized staff receive and inspect the asset.
7. Staff verify the asset's description, quantity, weight, and other applicable properties.
8. Staff record the verified details.
9. Asset is assigned to an available vault or storage compartment.
10. System generates a deposit confirmation and official storage receipt.
11. Customer receives confirmation in their dashboard.

Deposit statuses:

* Draft.
* Submitted.
* Pending Review.
* Awaiting Physical Delivery.
* Received.
* Under Inspection.
* Approved.
* Stored.
* Rejected.
* Withdrawn.

Maintain a clear history of every status change.

Asset Custody Records
Every asset must have an auditable custody history.
Record:

* Who received the asset.
* Who inspected it.
* Who verified it.
* Who approved it.
* Where it was stored.
* When it was stored.
* Any movement between vaults.
* Any access or retrieval.
* Any change in asset status.

Never allow an asset's custody record to be silently overwritten.

7. Monthly Vault Storage Billing
Implement a recurring billing system for customers who store valuables.
Every storage agreement should have configurable billing details.

Storage Agreement
Each agreement should contain:

* Agreement reference.
* Customer.
* Assigned vault.
* Assigned storage compartment.
* Stored assets.
* Monthly storage charge.
* Currency.
* Billing start date.
* Next billing date.
* Payment due date.
* Agreement duration.
* Billing frequency.
* Agreement status.

Support different pricing models:

* Fixed monthly storage fee.
* Storage fee based on compartment size.
* Storage fee based on asset quantity or weight.
* Custom negotiated pricing.

The company should be able to configure which pricing model applies.

Recurring Billing
The system should automatically:

1. Generate monthly invoices.
2. Notify customers before payment is due.
3. Notify customers when payment becomes due.
4. Record successful payments.
5. Update the next billing date.
6. Track outstanding balances.
7. Flag overdue accounts.
8. Notify administrators about overdue accounts.

Billing statuses:

* Upcoming.
* Pending.
* Paid.
* Partially Paid.
* Overdue.
* Failed.
* Cancelled.

Allow administrators to configure grace periods, late fees, and other billing policies.
Do not automatically confiscate, release, or dispose of stored assets because of unpaid charges. Any enforcement process must follow the company's approved contracts and applicable laws.

Customer Billing Dashboard
Customers should be able to view:

* Current storage plan.
* Monthly storage charge.
* Next payment date.
* Outstanding balance.
* Payment history.
* Previous invoices.
* Downloadable receipts.
* Billing status.

Allow customers to pay outstanding invoices through the configured payment gateway.

8. Withdrawal and Asset Release Management
Customers must be able to request the withdrawal or release of stored valuables.

Withdrawal Request
Allow customers to:

* Select the asset they want to withdraw.
* Specify the quantity or full asset.
* Select collection or approved delivery, where available.
* Select a preferred collection date.
* Provide additional instructions.
* Submit the request.

Withdrawal Workflow

1. Customer submits a withdrawal request.
2. System checks the asset's current custody status.
3. Administrator reviews the request.
4. Additional verification is performed where necessary.
5. Authorized personnel approve the release.
6. Staff retrieve the asset from its assigned storage location.
7. Staff verify the asset against its original deposit records.
8. Customer identity is verified.
9. Customer signs or acknowledges the release.
10. Staff record proof of collection or delivery.
11. Asset status and custody records are updated.
12. Customer receives a release confirmation.

Withdrawal statuses:

* Submitted.
* Under Review.
* Awaiting Approval.
* Approved.
* Preparing for Release.
* Ready for Collection.
* Dispatched.
* Completed.
* Rejected.
* Cancelled.

Implement multi-person approval for sensitive or high-value withdrawals.

9. Customer Dashboard
Create a premium, easy-to-use customer dashboard.

Dashboard Overview
Display:

* Welcome message.
* Total number of stored assets.
* Total number of active storage agreements.
* Current monthly storage charges.
* Outstanding invoices.
* Upcoming payment date.
* Recent transactions.
* Pending deposit requests.
* Pending withdrawal requests.

Dashboard Navigation
Include:

* Overview.
* My Gold Purchases.
* My Assets.
* My Vaults.
* Deposit Valuables.
* Withdrawal Requests.
* Storage Agreements.
* Billing and Payments.
* Invoices and Receipts.
* Transaction History.
* Notifications.
* Profile and Settings.
* Support.

My Assets
Display all assets currently stored by the company.
Each asset should have a dedicated details page showing its reference number, description, verified specifications, photographs, assigned storage location where appropriate, deposit date, and custody status.

10. Administrative Dashboard
Build an advanced administrative dashboard with role-based permissions.

Dashboard Analytics
Display:

* Total registered customers.
* Verified customers.
* Pending KYC applications.
* Total gold products.
* Available inventory.
* Total completed sales.
* Total stored assets.
* Total active vault agreements.
* Occupied storage compartments.
* Available storage compartments.
* Monthly recurring revenue.
* Outstanding invoices.
* Overdue payments.
* Pending deposits.
* Pending withdrawals.

Use charts and graphs to visualize business performance.

Administrative Modules
Create dedicated management pages for:

1. Customers.
2. KYC Verification.
3. Products.
4. Inventory.
5. Sales and Orders.
6. Vault Facilities.
7. Safe Deposit Boxes.
8. Asset Deposits.
9. Asset Custody.
10. Storage Agreements.
11. Recurring Billing.
12. Invoices.
13. Payments.
14. Withdrawal Requests.
15. Secure Deliveries.
16. Employees.
17. Roles and Permissions.
18. Reports.
19. Notifications.
20. System Settings.

Provide search, filtering, pagination, sorting, and export functionality where appropriate.

11. Roles and Permissions
Implement proper role-based access control.
Suggested roles:

Super Administrator

* Full platform access.
* Manage users, staff, roles, permissions, configurations, and all business operations.

Operations Manager

* Manage vault facilities, storage assignments, deposits, withdrawals, and operational workflows.

Vault Officer

* Receive assets.
* Inspect and verify assets.
* Record vault movements.
* Process approved withdrawals.

Sales Manager

* Manage products, inventory, orders, pricing, and sales.

Finance Officer

* Manage invoices, payments, recurring billing, refunds, and financial reports.

Customer Support

* View customer accounts.
* Handle enquiries.
* Manage support requests.
* Access permitted customer information.

Customer

* Access only their own profile, purchases, assets, agreements, invoices, and requests.

Permissions must be enforced by the backend, not just hidden from the frontend.

12. Payments and Financial Management
Integrate a reliable payment gateway suitable for the company's operating jurisdictions.
Support:

* Online payments.
* Bank transfer recording.
* Manual payment verification.
* Payment references.
* Invoice generation.
* Receipts.
* Refund tracking.
* Payment reconciliation.

Keep gold purchases and storage service charges distinguishable in financial records.
Implement secure payment webhook processing.
Prevent duplicate payment processing through idempotency.
Never store raw card information.

13. Notifications
Implement a centralized notification system.
Support:

* In-app notifications.
* Email notifications.
* SMS notifications where required.
* Optional WhatsApp notifications.

Important notification events:

* Account registration.
* KYC submission.
* KYC approval or rejection.
* Purchase confirmation.
* Payment confirmation.
* Deposit request submission.
* Asset received.
* Asset successfully stored.
* Storage agreement activated.
* Upcoming monthly payment.
* Payment overdue.
* Payment received.
* Withdrawal request submitted.
* Withdrawal approved.
* Asset ready for collection.
* Asset successfully released.

Allow administrators to configure notification templates.

14. Reports and Audit Logs
Implement business reporting and operational accountability.
Reports should include:

* Sales reports.
* Inventory reports.
* Customer reports.
* Stored asset reports.
* Vault occupancy reports.
* Monthly recurring billing reports.
* Outstanding payment reports.
* Deposit reports.
* Withdrawal reports.
* Financial transaction reports.

Audit Logs
Record important activities throughout the system.
Every audit entry should contain:

* User or staff member.
* Action performed.
* Affected record.
* Previous value where relevant.
* New value where relevant.
* Timestamp.
* IP address or session context where appropriate.

Sensitive actions such as changing asset ownership, moving stored assets, modifying billing agreements, and approving withdrawals must be auditable.

15. Security and Data Protection
Security is a core requirement, not an optional feature.
Implement:

* Secure authentication.
* Strong password hashing.
* Role-based authorization.
* Server-side validation.
* API access control.
* Rate limiting.
* Secure file uploads.
* Encrypted sensitive data where appropriate.
* Secure session handling.
* Audit logging.
* Protection against common web vulnerabilities.
* Database access restrictions.
* Backup and recovery procedures.

Use a least-privilege approach.
Customer A must never be able to access Customer B's financial records, identity documents, or asset information.
Sensitive vault access information should only be available to specifically authorized employees.
Do not expose sensitive physical vault details unnecessarily in customer-facing interfaces.

16. Suggested Data Models
Design a normalized and scalable database structure.
Consider the following entities:

* User
* CustomerProfile
* Employee
* Role
* Permission
* KYCApplication
* KycDocument
* Product
* ProductCategory
* ProductInventory
* ProductSerialNumber
* ShoppingCart
* Order
* OrderItem
* Payment
* Transaction
* VaultFacility
* StorageUnit
* StorageAgreement
* DepositRequest
* StoredAsset
* AssetDocument
* AssetCustodyEvent
* VaultMovement
* WithdrawalRequest
* WithdrawalItem
* Invoice
* InvoiceItem
* BillingSchedule
* Notification
* SupportTicket
* Appointment
* AuditLog
* SystemSetting

Establish proper relationships, indexes, constraints, and validation rules.
Avoid duplicating financial and asset records.
Use immutable transaction and custody event records where appropriate.

17. User Interface and Design Direction
The platform should look like a premium international precious-metals and private wealth services company.

Visual Direction
Use a sophisticated visual identity:

* Deep navy or near-black backgrounds.
* Metallic gold accents.
* White and warm ivory surfaces.
* Elegant typography.
* Premium imagery of gold bars, gold coins, diamonds, jewellery, and secure vault facilities.
* Subtle animations.
* Refined spacing.
* Clean dashboard layouts.
* Professional data tables.
* High-quality icons.

Avoid excessive gradients, unnecessary animations, and generic startup-style designs.
The design should communicate:

* Trust.
* Security.
* Wealth preservation.
* Professionalism.
* Privacy.
* Financial credibility.

Responsive Design
Ensure the entire platform works on:

* Desktop.
* Laptop.
* Tablet.
* Mobile devices.

Customer-facing pages must be especially mobile-friendly.
Administrative dashboards should be optimized for desktop while remaining usable on tablets.

18. Technical Engineering Standards
Follow the existing project's technology stack unless there is a strong architectural reason to change it.
Write:

* Modular and maintainable code.
* Reusable components.
* Clean API services.
* Well-structured database models.
* Consistent error handling.
* Strong validation.
* Secure authorization.
* Proper loading and empty states.
* Meaningful success and failure feedback.

Avoid:

* Hardcoded business data.
* Fake transactions.
* Mock payment success.
* Placeholder functionality presented as complete.
* Duplicated business logic.
* Unnecessary dependencies.
* Insecure frontend-only permission checks.

All important business operations must be persisted and validated on the backend.
Build proper API documentation and automated tests.

19. Important Business Rules
The following rules are essential:

1. Every stored asset must belong to a customer.
2. Every accepted deposit must have a unique asset reference.
3. Every stored asset must have a traceable custody history.
4. Every active storage agreement must have an associated billing configuration.
5. Monthly invoices must not be duplicated.
6. Occupied storage compartments cannot be allocated to another customer.
7. Assets cannot be withdrawn without the appropriate verification and approval.
8. Only authorized personnel can verify deposits and release assets.
9. Every financial transaction must have a unique reference.
10. Every critical administrative operation must be auditable.
11. Customers can only access their own records.
12. An asset's stored status must remain consistent with its custody and storage records.
13. Failed payments must not be treated as successful payments.
14. Historical invoices and payment records must remain accessible.
15. All business policies, fees, billing rules, and approval thresholds must be configurable.

Do not assume business rules that have not been confirmed with the company.

20. Implementation Strategy
Do not attempt to implement the entire system in one uncontrolled development process.
Break development into phases.

Phase 1 — Foundation

* Codebase assessment.
* System architecture.
* Database design.
* Authentication.
* Authorization.
* Customer onboarding.
* Main application layout.

Phase 2 — Public Website and Gold Commerce

* Marketing website.
* Product catalogue.
* Product management.
* Shopping cart.
* Orders.
* Checkout.
* Payments.

Phase 3 — Vault Management

* Vault facilities.
* Storage compartments.
* Customer deposit requests.
* Asset verification.
* Asset custody records.
* Storage allocation.

Phase 4 — Billing and Withdrawals

* Storage agreements.
* Monthly recurring invoices.
* Payment processing.
* Outstanding balances.
* Withdrawal requests.
* Asset release workflows.

Phase 5 — Administration

* Employee management.
* Permissions.
* Analytics.
* Reports.
* Audit logs.
* Notifications.

Phase 6 — Quality Assurance and Deployment

* Security testing.
* Functional testing.
* Integration testing.
* Performance optimization.
* Mobile responsiveness.
* Production deployment.
* Documentation.

At the end of every phase, ensure that implemented features work correctly before proceeding.

21. Expected Deliverable
The final product should be a fully functional Imperium Vault Guard business management platform.
It should allow a customer to register, verify their identity, purchase gold, request storage, have their valuables physically received and verified, receive an official deposit record, pay recurring monthly storage charges, and request withdrawals when needed.
It should also allow company administrators and authorized employees to manage the entire operation from a centralized dashboard.
The guiding principle is simple:
Build a secure, professional, end-to-end platform that connects gold commerce, physical asset custody, vault management, recurring billing, and customer relationship management into one integrated system.
Prioritize business correctness, security, traceability, usability, and scalability over simply producing attractive screens.
Before implementation, provide:

1. An assessment of the existing codebase.
2. A proposed system architecture.
3. A proposed database schema and entity relationships.
4. A complete module breakdown.
5. A phased implementation roadmap.
6. Any critical business questions that require clarification.

Then proceed with implementation phase by phase, preserving existing working functionality.

## Evidence Boundary

This is the user's draft product brief plus their answers to four architecture questions. It describes intended scope; it does not confirm the company's business rules, prices, jurisdictional obligations, or claims shown on the current public site.
