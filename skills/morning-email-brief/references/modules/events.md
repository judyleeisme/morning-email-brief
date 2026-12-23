# ☆ Events you might be interested in

Runs only on `events.days` (default Mon + Thu), **plus the first run after setup**, so they see
what it looks like. Skip if a brief already sent today
included an Events section. If `events.search_every` is `every_other_week`, also skip it when a
brief in the last 13 days had one.

## What they asked for
Two lists from setup drive every pick:

- **`events.activities`**: the *kinds of things*, ranked. Each maps to a row symbol:
  | key | means | symbol |
  |---|---|---|
  | `network` | networking & meeting people (founder dinners, salons, demo nights, meetups) | ◆ |
  | `music` | concerts & live music | ♡ |
  | `culture` | arts & culture (museums, galleries, theater, film, readings) | ✿ |
  | `learn` | talks, workshops, classes, hackathons | ✎ |
  | `food` | food & drink (supper clubs, tastings, pop-ups) | ✱ |
  | `wellness` | movement & wellness (run clubs, yoga, sound baths, hikes) | ❀ |
  | `wildcard` | interesting one-offs that don't fit a box | ★ |
- **`events.people`**: the *rooms* they want to be in, ranked (e.g. founders & investors,
  AI builders, designers & researchers, artists & musicians, people new to the city).

A great pick matches a top activity **and** puts them near their kind of people.
Signals of a good room: a named host with real standing, a capped or approval-only
RSVP, a visible guest list, a format that lets people actually talk.

Always exclude `events.exclude` (defaults: generic mixers, job fairs, 300-person
panels with no mingling, webinars, pay-to-pitch, sold out with no waitlist, anything
you can't verify, anything while they're away).

Every pick gets a **"Who's there" line** (`room` field, ≤14 words): who will actually be there and why it's
worth the evening, taken from the event page or email. If the source doesn't say,
describe the format. Never invent names or numbers.

## Sources: only the ones they switched on (`events.sources`)
Budget: ~10 web searches/fetches per edition. The browser sources (marked Claude in
Chrome) are **not** read here; they come from the latest events scout
(`events_scout.md`), which runs on their computer whenever it's on. In `events.mode: lean`
there's no scout; skip those rows.

| Source | How | Needs |
|---|---|---|
| `email` (always on) | Last 10 days of newsletters that list events, plus invites: `(partiful OR lu.ma OR eventbrite OR "you're invited" OR RSVP) newer_than:10d`. Personal invites are high-signal. | Gmail |
| `luma` | 1–2 searches/fetches of lu.ma for `{city}` + activity/people keywords. | web |
| `partiful` | Public: `site:partiful.com {city}` searches. **Account mode** (if `partiful.mode: account`): open partiful.com in their browser and read upcoming invites and the "friends are going" feed. | web, or Claude in Chrome |
| `eventbrite` | 1 search for `{city}` + top activity. | web |
| `spotify` | Open open.spotify.com in their browser, read their most recent ~15 playlists, collect artists (weight artists who appear in several), then check ticket sites for those artists in `{city}`. Falls back to `events.sources.ticketing.favorite_artists`. | Claude in Chrome |
| `clubs` | Members clubs, museums, or venues in `events.sources.clubs` (e.g. a members club, a museum membership). Read their "what's on" emails; if `mode: account`, read the club's events page in their browser. Skip anything already booked. | Gmail, or Claude in Chrome |
| `ticketing` | Ticketing sites in `events.sources.ticketing.sites` for its `favorite_artists`; note the lowest listed price. | web |
| `culture` | Museum, gallery, and talk calendars in `{city}` (only if budget remains). | web |

**Browser sources are read-only.** Work in a new tab and close it when done; never
RSVP, buy, join a waitlist, follow, message, log in or out, or change a setting. If a
site shows a login wall, skip it and set `notice` ("Sign back into {site} in Chrome"), so the
user knows. If the browser isn't reachable, use the email and web sources
only; mention it in your final reply, not in the email.

**Every time shows its time zone**, written compactly: "9:30am PST", "7pm EST"
(the renderer adds the abbreviation from the `tz` field, so PST/PDT and EST/EDT switch
automatically). Use the time zone of where the thing happens.

## Verify, then choose
Verify every pick: real date and time, venue, still open or waitlist, and a direct link.
An event in an official invite or club email counts as verified. If a calendar is
connected, set `conflict: true` when a pick overlaps one of their events (never name it),
and `open: true` when it falls on an evening with nothing else on their calendar after
5pm; the renderer marks it "✓ open evening". When two picks are equally good, prefer the
one on an open evening.

Choose up to 8 events, ordered by their activity ranking, with at most 3 of any one
activity so the mix stays varied. Add up to 2 **ongoing** exhibitions (date ranges).

**No repeats:** open the last brief that had Events and drop anything already listed.

## Output (into brief.json → `events`)
```json
{"city": "…", "edition": "Mon", "tz": "America/New_York",
 "items": [{"name": "…", "kind": "network|music|culture|learn|food|wellness|wildcard",
            "date_iso": "2027-01-14", "time": "7pm", "tz": "(optional, if different from the section's)", "venue": "…", "area": "…",
            "source": "Partiful invite", "room": "…",
            "action": "RSVP|Apply|Request|Book|Waitlist|Tickets|Info",
            "url": "https://…", "conflict": false, "open": true}],
 "ongoing": [{"name": "…", "venue": "…", "until": "Feb 2", "url": "https://…"}],
 "notice": "Sign back into Spotify in Chrome so concerts show up again. (only when needed)"}
```
