# Imperium: React Email, Every Status Update, Notifications Feed, Business Section Removed

- Date: 2026-12-20
- Author: User (correction and directives, in chat to Claude Code)
- Context: follow-up to the five Imperium items (website sign in, visible tracking, the old logo, the shipment tracking email, notifications and support). The user attached a screenshot of the website dev server with no Sign in visible and a sample "Shipment Status Update" email from an unrelated shipping brand (blue header, greeting, "your shipment with tracking number … is currently Placed", a "Track Your Shipment" button). The sample's names and numbers are not recorded here.

## The user's words (expletives elided)

> I still don't see the sign in and also let's remove the for business section and everything concerning that.
>
> about the emails why [...] are they not built with react, can't [...] see my other projects
>
> and know that every status updates sends a mail to the customer no just the creating, I have added a sample email for you to see
>
> and I still don't see the notifications feature to

## What was done in response (same session)

- Website: the Sign in link now defaults to the live customer portal (`https://account.imperiumvaultguard.com/sign-in`) when no portal URL is configured; the For businesses page, homepage section, nav links, service, enquiry topic, FAQ entry, confirm-list claims and copy were removed, and `/business` redirects to the homepage.
- Foundry-Backend: every email template was rebuilt as a React Email component (`@react-email/components`, Tailwind with `pixelBasedPreset`, a shared layout, `render` plus `toPlainText`), as in the user's compFlow and Bora backends. The shipment customer is emailed at booking and on every status update (an event that becomes the latest live event; a backfilled earlier event sends nothing). A customer notifications domain (feed keyed by customer record, one item per event, email alongside) now carries shipment, invoice issued, identity decision and appointment confirmed, moved or cancelled notices, with portal GraphQL operations for the feed, unread count and marking read.
- Customer portal: a Notifications page (all or unread, paged, opening one marks it read), a Notifications sidebar entry with the unread count and a bell in the phone bar.
