# ✿ Today's meetings (calendar + weather where you'll be)

Needs a calendar connection (e.g. Google Calendar). Read today's events from
`today.calendars` (default: all calendars they own).

**Events:** list up to 6 timed events: `time` ("9:30am"), `title`, optional `where`.
Set `today.tz` to the IANA time zone the user is in today (e.g. `America/Los_Angeles`).
**Every time shows its time zone**, written compactly: "9:30am PST", "7pm EST"
(the renderer adds the abbreviation from the `tz` field, so PST/PDT and EST/EDT switch
automatically).
For `where`, use a short place name: a venue, neighborhood, or city ("Pasadena",
"Zoom"). Never show a full street address, especially not their home's.
Skip all-day reminders, declined events, events that already ended before a scheduled brief is
sent (**in a first run or preview, keep all of today's events**, even if it's evening, so they
see a real example), and anything matching `today.hide` (e.g. focus blocks, meals). Show times in the
time zone the user is in today (their trip city if ➶ Trip mode says they're away), even
when an event was created in another time zone.

**Weather where they'll be** (skip all of this if `weather.show` is `false`; see `weather.md`):
1. Home weather: run `scripts/weather.py --city "{profile.home_city}" --lat {lat} --lon {lon} --tz {time zone} --units {weather.units}`;
   that's the weather widget beside the headline.
2. For each event with a physical location in a **different city or area** from home
   (skip "Zoom", "Home", phone calls), run
   `scripts/weather.py --city "{place}" --lat {lat} --lon {lon} --tz {time zone} --units {weather.units} --compact` and set the event's `weather` to the
   result (e.g. "☂︎ 50°"). Use the city/neighborhood name, not the street address.
   Call the script once per distinct place.
3. If **most of today** happens somewhere else (a trip, a day out of town), make that
   place the main weather widget and mention home only if it matters.

**Trip line** (if ➶ Trip mode is on and today is a travel day): see `trip.md`; put
its one-liner in `today.trip`.

Empty calendar → `"today": {"items": []}`; the renderer says "Wide open today." Keep it to
the list: no commentary line under it.
