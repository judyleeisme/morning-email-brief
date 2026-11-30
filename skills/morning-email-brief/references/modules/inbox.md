# ☆ Possible action items (inbox triage)

Non-newsletter mail in the window that is **interesting or needs action**:

- real people writing to the user (prioritize `inbox.vip` if configured)
- invitations and RSVP requests from people they know
- deadlines, bills, renewals, free trials ending, or appointments that need a step
- notices from artists, venues or organizations they follow (`inbox.follow`)

Skip: routine notifications, shipping, receipts, 2FA/sign-in codes, marketing,
generic event promos (those belong to ⌂ Out & about), and anything in `inbox.ignore`.

**Waiting on** (if `inbox.follow_ups.enabled`): search mail the user *sent* to a real
person 3–`inbox.follow_ups.days` days ago (default 7) that asked a question or made a
request and still has no reply in the thread. Add at most 2 of these.

Pick **2–6 items** total, ranked by urgency. Tag each:
- `act`: needs them (reply, pay, sign, decide)
- `wait`: they're waiting on someone else (a nudge might help)
- `fyi`: good to know

One line each: **who**, then what and by when, **in your own words** (never paste the
email). Link = the thread URL.

Nothing qualifies → `inbox.items = []`; the renderer shows "Nothing needs you today ☆".
