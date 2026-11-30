---
type: source
status: active
created: 2026-11-28
updated: 2026-11-30
tags: [altin, mobile, react-native, ui, design, correction]
sources:
  - ../../raw/sources/2026-11-28-altin-booking-first-ui-not-drafted.md
  - ../../raw/sources/2026-11-28-altin-book-flow-and-glass-direction.md
confidence: high
---

# Altin Booking-First UI: The Drafts Are The Visual Target

## Source

- Raw file: [Built booking-first UI rejected as not matching the drafts](../../raw/sources/2026-11-28-altin-booking-first-ui-not-drafted.md)
- Date: 2026-11-28
- Author: the user, after checking the app on the simulator
- Ingested: 2026-11-28

## Core Claims

- User correction, 2026-11-28: the approved booking-first drafts (`docs/proposals/booking-first/mockups.html` and `screens/*.png`) are the visual target, not just a content and wording guide. A screen that reuses the drafted sentences but keeps the old look is not done.
- The user's UI standard is the one recorded in the vault and shown by the LivelyCura app redesigns (SERLP Mobile is the method and quality bar, never a template). Agents must read those before Altin UI work, not rely on the repository's summary of them.
- The rejected state: phase-0-hosted old screens in Book, Money, More and the fleet tabs, and a rebuilt Orders tab drawn with pre-booking-first shared components (uppercase section labels, dotted four-tone status badge, filled dark avatars and call buttons, 24/800 titles, no shared large-title header, legacy order-page sections left as they were).

## Useful Details

- Build order that follows the SERLP method: change the shared primitives first (theme tokens, a shared large-title tab header, section heading, status pill, avatar, call button, rows card, tab bar, sheet shell), then rebuild each tab against its PNG, one tab at a time with the owner checking on the device.
- Before calling a tab done, compare the device screenshot side by side with the drafted PNG, in light and dark.
- The drafts are light-only. Dark mode has to keep the drafted structure using the theme's dark tokens.
- The drafts conflict with some standing repository rules, so these need the owner's decision rather than an agent's choice: the organization line on tab headers versus "don't repeat the active organization's name in headers", weight 700 versus the theme guide's 800 titles, one outline icon set versus "don't swap icons not mentioned", and 0.5 versus the 0.3 card border.

## Connections

- [[../projects/altin-partner-mobile|Altin Partner Mobile]]
- [[altin-booking-first-approval|Altin Booking-First Plan Approval]]: the approval of the plan and drafts this correction enforces.
- [[altin-ui-serlp-reference-correction|Altin UI SERLP Reference Correction]]: the method and quality bar the user points to.

## Contradictions Or Tensions

- The approved drafts use sentence-case section headings, while the 2026-11-24 approved baseline (commit `ec4c43f`) had uppercase tracked More labels. Best current reading: the later approved drafts govern every booking-first screen.

## Decisions (user, 2026-11-28)

- The organization line ships on tab headers as drafted ("Apple Street ⌄", tap to switch; outlet staff see "Org · Outlet" without a chevron). It supersedes the 2026-09-11 "don't repeat the active organization's name in headers" rule for tab roots.
- The drafts' type scale is adopted app-wide: 26/32 large title, 17/22 section headings, 15.5/21 row titles, 13/18 small text, 11 labels, and nothing heavier than weight 700. It supersedes the theme guide's weight-800 titles.
- One stroke-outline icon set (Feather style, the drafts' glyphs) everywhere: tab bar, headers, rows, pills, buttons and every screen.
- Build order: shared foundation first, then the Orders tab and order page against S5 and S6, checked side by side on the device in light and dark, then the owner checks before the next tab.

## Book flow and glass (user, 2026-11-28, later the same day)

- Raw file: [Start with the Book screens; real iOS glass](../../raw/sources/2026-11-28-altin-book-flow-and-glass-direction.md)
- Build order changed: the shipper Book screens S1, S2, S3 come first, ahead of the Orders tab.
- The Book header shows only the organization switcher on the left and the notifications bell on the right. There is no "Book a delivery" title.
- From is the outlet. To is a searched address, as in the web partner app; members never type latitude and longitude.
- Flow order: route, adding items, who pays, choosing the vehicle, then booking.
- The bottom tab bar and the buttons must be proper iOS Liquid Glass, not the solid look the app showed.
- As built the same day (not yet signed off by the owner):
  - Controls use regular interactive glass, and the glass keeps only its shape.
  - The tab bar fades only the strip under itself, so content scrolls behind the glass. This reverses the earlier rule of a fade behind the bar.
  - react-native-screens 4.16's experimental native `BottomTabs` was tried and dropped. The native iOS 26 bar needs a newer Expo SDK.
  - To uses the API's `geocodeByAddress`, so there's no mobile Google key.
  - Owner corrections later that day:
    - The Book header goes back to the pre-redesign organization switcher (brand well, "ORGANIZATION ⌄", the name) with the bell. No glass pill.
    - The pickers drop their title row and put the search bar in the header, with a smaller back button and a lighter light-mode shadow.
    - To gets a ⌄ so it reads as tappable.
    - A quick-pick item opens the item sheet in one tap.
    - The S2 summary card says it can be changed.
    - Address search goes to Google, as on the web (`EXPO_GOOGLE_MAPS_API_KEY`).
      - Built on Places API (New) only: autocomplete, Essentials-field details, and the web's wider text search when autocomplete finds nothing. The legacy Places web service accepts only IP restrictions, so it can't serve an app-restricted mobile key. The key needs Places API (New) enabled; restrict it to the iOS bundle ids and to the Android package plus signing SHA-1 (`EXPO_GOOGLE_ANDROID_CERT_SHA1`). The web's referrer-restricted key won't work from the app.
    - Everything on the Book tab moves to `src/booking`, so Orders stands alone.
  - Owner corrections, 2026-11-29:
    - The tab bar is a bit smaller: a 56 pt capsule with 21 pt icons (the drafts have 64 and 23), 20 pt from the screen sides. Labels stay 11 pt.
    - The tab bar is Apple's native iOS 26 Liquid Glass bar on iPhone (iOS 26.1+), as on SERLP Mobile: React Navigation's native tab navigator with SF Symbols and iOS's own selection lens. SERLP's drawn bar (sliding Reanimated pill) is only its fallback; Altin's drawn bar now matches that fallback. The owner rejected the drawn bar as "not how the SERLP bottom tabs work".
    - It needs react-native-screens 4.24.0 with @react-navigation/bottom-tabs 7.15.13, pinned exactly on Expo 54: screens 4.25+ needs React Native 0.82, bottom-tabs 7.16+ needs screens 4.25, and screens 4.16's experimental `BottomTabs` double-delivered taps. The pin needed a pod install and a native rebuild.
    - The drawn fallback bar is 62 pt, the native bar's height, so both bars are the same size.
    - Orders tab: no organization line in the header (this narrows the earlier "org line on tab headers" decision for Orders). Search swaps the Now / Needs you / Earlier chips for a glass search field over every order and turns into a close button, which clears the search and brings the chips back on the segment you were on.
    - Order page (S6), built the same day: the reference as the title; the outcome card, Money with bold amounts, the rider rating, the riders relay ported from the web's `describeOrderRiders`, and Book again, as drafted. Every other fact moved into one Details card of rows that open in place. Share is left out because the API has no tracking link. Cancel is left out because the draft marks it API-pending, though the API has `order.cancel`.
    - Book again carries a `BookAgainDraft` through navigation params, so Orders and Booking don't import each other. Orders created through the API can name the pickup outlet without its id, so Book matches the outlet by id, then by name, and searches by name when the outlet isn't on the first page.
    - The owner signed off the order page (S6) and moved to Money the same day ("yeah sure move to the money").
    - Money (S7), shippers, built the same day: Cash to confirm first (rider, goods cash, the reference's short code, Confirm asked first), This month, Invoices outstanding first with View, then links to transactions, statement, settlements and tips; a red count of unconfirmed cash on the Money tab, capped at 99+. Fleets keep the phase 0 row list until F5. The API has no partner figure for spend or for what discounts covered (the revenue and commission report is deprecated and counts cash-on-delivery goods; `revenueSummary` is super-admin only), no invoice due date and no invoice payment, so This month gives only the delivered count, and there is no "due" or Pay. Production showed more than 1,100 unconfirmed cash orders on one business and daily invoices, so the card's count pill adds amounts only when every order is loaded, and an invoice covering one day is titled with that date.
    - Money header (owner correction, same day): no organization switcher; the title with the notifications bell on the right, on one line as on the Orders tab. This narrows the S7 draft's organization line for Money.
    - Money invoices (owner correction, same day): no View button on each invoice; the whole row opens it. This drops the S7 draft's View.
    - Money invoices redesigned once the buttons went (owner asked, same day): a ledger. One sentence says what the business owes (each unpaid invoice's total less its recorded payments, summed only when every unpaid invoice is loaded), then rows with the state and item count on the left and the total right-aligned. Production's sum matched the full outstanding list exactly (GHS 158,632.00 over 7 invoices, the older four weekly).
    - The owner signed off Money (S7) the same day and moved to More (S8).
    - More (S8), built the same day: the organization card with type and role; Your business with counts (Outlets, Saved items, Discounts "N to use now", Team); Help and account (Help "N open", Profile, Appearance as a sheet); Owner tools (Reports, API keys and webhooks as one row, Roles, Compliance, and "Open the full portal" hidden until the portal's address is configured, because no address for it exists in either repository). Notifications left More for the tab bells, except for a member with no bell.
    - New with S8: Discounts (read-only, the web's wording; members never see codes), Saved items (the catalog: list, create, edit, delete; updates send only changed fields because the API patches by omission), Team "Can book from" (invite and Change outlets; an admin role is never limited; nobody changes their own), and the outlet add form with name, pin and contact first and the rest folded. The pin is still typed coordinates: a map needs react-native-maps and the Maps key.
    - More correction (owner, same day): Saved items is not wanted and was removed. More must carry what the web partner app keeps under Orders: Tips, Sponsored discounts and Dispatch links ("Linked fleets" for shippers, "Linked shippers" for fleets). Both new screens are read-only, as on the web, because Altin records and changes them. Production's four sponsored discounts are all switched on but past their end dates, so More shows a plain count rather than "N active".
    - Folder rule (owner correction, same day): every feature reached from More lives under `src/more/<feature>`, never a new top-level `src` folder. The owner moved Discounts, Dispatch links and Tips there by hand; Sponsored discounts and Tips' detail page followed, with their imports into Orders' shared pieces made absolute.
    - Outlet staff (S9), built the same day on the owner's "move to the next": the tab set and locked From already existed; Book now shows "Your regulars" for staff (the people their outlets send to most, from the latest 100 orders, two or more deliveries), with Again repeating the last delivery through Book again. The orders API refuses a page over 100. The More card names the staff member's outlet. Not built: the draft's current-location button on To.
    - The owner signed off outlet staff (S9) and asked for the fleet next. Fleet F1–F6, built the same day on a real fleet organization (ALTIN DISPATCH): Today, Riders, the rider page with the web's order steps and its ten failure reasons, fleet Orders (Moving, Done today, Failed, All), fleet Money and fleet More. Rider states follow the web's dispatch rules (no location for over 15 minutes, at capacity, carrying, free). The order steps were never exercised against production.
    - Findings: the couriers and orders APIs refuse more than 100 per page; the COD reconciliation report answers "Reports temporarily disabled" on production, so riders' cash can't show; partners have no API for orders waiting for a rider; `courierLocation` is a subscription, so a rider map needs a WebSocket link and `react-native-maps`.
    - Fleet headers (owner correction, same day): the fleet tabs must use the shipper headers. The first tab of every set (Book, Today) is the organization switcher on the left and the bell on the right with no title; every other tab (Orders, Riders, Money, More) is its title and buttons with no organization line, and fleet Money gets the bell like shipper Money. This supersedes the drafts' organization line over each fleet title.
    - Today rejected and redesigned (owner, same day): the build matched draft F1, yet the owner disliked its look and layout as a whole ("the ui look and how the whole screen is designed"). On real data the draft broke down: Needs you listed about 90 riders as tall sentence rows with red text links, and carrying plus free covered only the first 100 of 283 riders on shift. The rebuild uses the card language the owner signed off on Money: Right now and So far today as figure cards, and Needs you as a titled card of rider rows (initials, what is wrong in one line, a call button) with the worst five and See all opening a full list with the web's lenses (All, Full, No update, Idle). It reads every rider on shift in pages of 100 so the figures add up. Lesson: a draft-faithful screen can still fail the owner; when a draft's layout doesn't survive real data, redesign it in the language of already signed-off screens rather than defend the draft.
    - The owner signed off only the shared headers and the redesigned Today screen, not the fleet app (correction, same day: "that doesn't mean you are done"). The rider page, fleet Orders and fleet Money still need work, and Today's Needs you must show the draft's four kinds: riders needing a reassignment, riders at full capacity, riders online with no deliveries, and riders holding money. Lesson: record a sign-off for exactly what the owner approved; one screen's approval says nothing about the rest.
    - Rework after that correction (same day, awaiting the owner): Needs you shows the four kinds (orders to move, full, no deliveries, holding cash), the worst of each on Today; the rider page gained the vehicle, short references, real areas, held cash and one Details card in place of the old tables; fleet Orders gained Waiting (booked orders no rider has taken, which fleets do see, so the earlier "no API for waiting orders" was wrong) with business names on cards; fleet Money reads riders' cash from orders and adds the top rider. Findings: partners read courier `balance` as null on production, so a rider's cash comes from today's delivered cash orders with `isCashReconciled: false` (summed `amountToCollect`), which works while Altin has the COD report paused; the earnings report has no per-rider figures, so "Top today" ranks by deliveries from the fleet leaderboard.
    - Owner corrections (2026-11-30): (1) an action must look like a button: Reassign became a solid red button and the list no longer shows "Reassign" as a status pill; (2) the rider page needs the drafted map: `react-native-maps` added (owner approved the install and rebuild), pin from the rider's latest availability session with a location, as the web does; (3) Orders' Moving shows only moving orders, and All groups every open order by stage (waiting for a rider, moving, pick up, at drop-off). Also: riders' cash now covers the last 24 hours so it survives midnight. Gotcha: the first launch after a native rebuild failed with "[runtime not ready]: Property 'MessageQueue' doesn't exist"; one Reload fixed it (Metro race, not a code fault).
    - Orders chips (owner correction, same day): All comes first and the tab opens on it (All · Moving · Waiting · Done today · Failed), as Riders' "All" group chip does.
    - Rider map (owner: "the map is wrong", same day): rebuilt to draft F3, a quiet 132 pt muted Apple map with no places, buildings, compass or scale, the drafted pin, and "Last seen near <place>, <time> ago" from the API's `reverseGeocode`; the pin now takes the freshest session location. The owner asked why " Maps · Legal" shows bottom-left: MapKit's licence requires Apple's logo and Legal link on every Apple map, so they stay (Google Maps would show Google's logo and needs a key).
    - Rider map, second correction (owner, same day: never shrink the map; show the rider's current location, zoomed in enough; "someone said I should try using open maps"): switched to OpenStreetMap through MapLibre with OpenFreeMap tiles (free, no key; owner chose it over Apple Maps), 200 pt, street-level zoom, following the rider every 20 s. Root cause of "the map is wrong": the API ignores the availability sessions query's courier filter and returns other riders' sessions, so the pin was another rider's place (Oscar showed in Kumasi while in Accra). Fix: read the fleet's active sessions freshest first and match the rider by id on the phone, plus the order's own rider positions when newer. The web partner portal's map uses the same filter and likely shows the same wrong pin. OpenFreeMap's dark style lacks street and place labels, so the light style's labels are added to it in dark colours.
    - Availability history (owner said "Yes, fix it", same day): the list opened from a rider showed other riders' sessions for the same reason. It now matches the rider on the phone, reading 100 a page until 20 show or 1,000 are read, and says when the cap cuts it short. The vehicle filter does work (a new vehicle's list came back empty at once).
    - The owner signed off the rider map (OpenStreetMap at street level, the rider's current location) and a rider's Availability history (same day: "Both look right"). The rest of the rider page, Needs you, fleet Orders and fleet Money still await sign-off, one screen at a time.
    - The owner then signed off the whole rider page (same day: "Rider page is right"): the status card with the vehicle and map, active orders with their next step, the Today card with earnings and held cash, and the Details card. Needs you, fleet Orders and fleet Money still await sign-off.
    - The owner signed off the Needs you list next (same day: "Needs you is right"): the four kinds as chips (Reassign, Full, No deliveries, Holding cash), the solid red Reassign button, and pills that only state the problem. Fleet Orders and fleet Money still await sign-off.
    - Search fields stay Liquid Glass and carry the same shadow as the back and bell buttons. A solid, shadowless field was tried and rejected. The heavier search shadow came from the glass getting a 999 pt corner radius (the field had only a minHeight); a fixed height lets `GlassSurface` cap the radius as it does for the buttons.
    - Search field fixes (owner, 2026-11-30: the placeholder wasn't aligned with the search icon, and the field that opens on Riders and Orders was small): the text input now fills the glass well's height, because at its own height iOS drew the placeholder low and clipped its descenders; the field that swaps in for chips is 48 pt (the form fields' height), list-header fields stay 42 pt beside their buttons, pickers and sheets 40 pt. The owner approved it the same day ("Search looks right").
  - Prices: release builds ask on their own for invoiced orders. Cash orders and every development build wait for "See prices", because each price is a real production estimate.

## Open Questions

- What is the web partner portal's address, for More's "Open the full portal"?
- When will the API give partners a monthly spend and discount total, an invoice due date and invoice payment, so Money's This month sentence and Pay can match S7?
- Card border: the drafts draw 0.5, the standing rule is 0.3 (ask before changing). Kept at 0.3 until the owner says otherwise.
