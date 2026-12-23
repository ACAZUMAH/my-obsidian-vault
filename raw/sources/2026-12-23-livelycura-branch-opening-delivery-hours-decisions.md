# LivelyCura branch opening and delivery hours: owner request and accepted picks (2026-12-23)

## Owner request (verbatim)

> on the pharmacy portal we are going to add some feature to the custom apps section so right now we have the branches together with sells online, pickup, and delivery switches right but we can't be expecting them to always go and disabling them, so we going to add closing and opening time of each branch so once they close, it automatically disables and when it's opening time it enables, also there should be time delivery riders starts working and time they closes so when it's closing time allow only pickup orders and when the working delivery options are allowed, so let's cook

## Agent's listed picks (summary)

1. Automatic means read the clock on every look and order; the Sells online, Pickup and Delivery switches are never flipped and stay the manual override.
2. Hours per day of the week, each day can be Closed, with "Copy to all days".
3. Delivery start and end per day; empty follows opening hours; delivery hours must sit inside opening hours. Outside delivery hours while open, only Pickup.
4. A branch with no hours is open all day, as before; no migration.
5. A closing time earlier than the opening time runs past midnight and counts as the opening day.
6. The organization's existing time zone is read; no new time-zone settings.
7. Check City and Red and Hot: branch picker shows open/closed status; the nearest open branch is picked; all closed shows a closed note and turns Place Order off; Delivery greyed with its start time when delivery hours are over; refresh on checkout and on return to the app; the backend refuses late orders with a closing message. Closed branches stay listed.
8. Portal: Hours column and Edit hours form on the custom app Branches tab (same table as Online store), and an Opening hours section on each branch page; same permission as the switches.
9. serlp-mobile gets the switches (missing before) and the hours on branch detail plus a Branches list from Custom Apps.
10. Old app versions are refused at fee estimate and order time; the required store update moves users on.
Not included: ordering ahead for opening time.
Build plan: new feature/branch-hours branches cut from develop in livelycura-backend, livelycura-pharmacy-portal, serlp-mobile, livelycura-check-city-app and livelycura-red-and-hot-app; release backend first, then portal and serlp-mobile, then the apps.

## Owner answer (verbatim)

> Build with my picks
