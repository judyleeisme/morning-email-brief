# ☆ Possible action items (inbox triage)

Non-newsletter mail in the window that is **interesting or needs action**:

- real people writing to the user (prioritize `inbox.vip` if configured)
- invitations and RSVP requests from people they know
- deadlines, bills, renewals, free trials ending, or appointments that need a step
- notices from artists, venues, or organizations they follow (`inbox.follow`)

Skip: routine notifications, shipping, receipts, 2FA/sign-in codes, marketing,
generic event promos (those belong to ☆ Events), and anything in `inbox.ignore`.

**Waiting on** (if `inbox.follow_ups.enabled`): search mail the user *sent* to a real
person 3–`inbox.follow_ups.days` days ago (default 7) that asked a question or made a
request and still has no reply in the thread. Add at most 2 of these.

**Skip what the calendar already shows** (if ✿ Today's meetings is on): an email that only
confirms, moves, or reminds about an event that's already on their calendar isn't an action
item; the calendar sections show it. Mention a moved time there instead ("moved to 2:30pm
PST"). If an email shows a booking, ticket or meeting that is *not* on their calendar, list
it as `act` with "not on your calendar yet".

**Carry open items forward:** for each `act` or `wait` item from the last 5 briefs (see
SKILL.md Step 1), open its thread. Drop it if they replied, it was resolved (paid,
confirmed, cancelled), its deadline passed, or it's already in today's list. Otherwise
keep it and set `days_open` (days since it first appeared). Items open 5 or more days move
out of the list into `inbox.still_open` (who, a few words, `days_open`, link), shown as one
"Still open" line, so nothing disappears quietly and nothing nags forever.

Pick **2–6 items** total, ranked by urgency. Tag each:
- `act`: needs them (reply, pay, sign, decide)
- `wait`: they're waiting on someone else (a nudge might help)
- `fyi`: good to know

One line each: **who**, then what and by when, **in your own words** (never paste the
email). Link = the thread URL.

Nothing qualifies → `inbox.items = []`; the renderer shows "Nothing needs you today ☆".

Output:
```json
{"inbox": {"items": [{"tag": "wait", "who": "Jordan", "what": "…", "url": "https://…", "days_open": 3}],
           "still_open": [{"who": "Sam", "what": "sign the venue contract", "days_open": 6, "url": "https://…"}]}}
```
