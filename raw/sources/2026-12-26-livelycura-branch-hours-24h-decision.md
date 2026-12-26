# LivelyCura branch hours: open 24 hours with rider hours (2026-12-26)

## Owner concern (verbatim)

> some of the restaurants works all day but riders has closing hours, so with what you did they will still be issues. and even if i make it 12am to 11:59pm on the working hours, it tells the customers on the app that open till 11:59pm which is confusing them

## Agent's proposed approach (summary), accepted with "Sounds right", then "Start building"

1. Each day in the hours editors (portal and serlp-mobile) is Closed, Open 24 hours, or set times; the top "Open all day / Set hours" choice is removed and the week always shows.
2. Rider (delivery) hours can be set on a 24-hour day; Copy Monday copies 24 hours too.
3. A branch with no hours opens in the editor as every day 24 hours with delivery following opening; saving that unchanged keeps "no hours" (open all day).
4. A 24-hour day is saved as the same opening and closing time (00:00 to 00:00); the apps already show "Open 24 hours" for it, not "Open until 11:59 PM".
5. On a 24-hour day riders may work past midnight (for example 6 PM to 2 AM); delivery always stops when the branch closes (for example a closed next day stops delivery at midnight).
6. serlp-mobile shows a closing time of midnight in words; the portal's native time box cannot be relabelled.

## Outcome noted at capture

- Built on `feature/branch-hours` in backend, portal and serlp-mobile on 2026-12-26 and checked on screen; serlp-mobile shows "Midnight" (the longer "12:00 AM (midnight)" did not fit the half-width field). Not yet committed at capture.
