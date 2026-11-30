# ✈ Trip mode (optional)

Notices when the user is traveling and quietly adapts the whole brief.

**Detect trips** (check once per run, cheaply):
- calendar events that look like flights, trains or hotel stays in the next 14 days
- confirmation emails from the last 60 days: `newer_than:60d (subject:(itinerary OR "booking confirmation" OR "your flight" OR "your reservation" OR "check-in"))`
- `trip.manual` entries from the config (city + dates) always win

From these, work out: destination city, dates away, and today's travel legs.
Store nothing new in the config unless the user asks.

**While away** (today falls inside a trip):
- Weather: use the destination city as the main line.
- Out & about: switch `city` to the destination, and keep only events during the stay.
  Back home, skip events dated while they're away.
- Headline may nod to the place (one word, not a travel guide).

**Travel day** (a flight, train or check-in today): write one line for `today.trip`, e.g.
"Flight at 4:10pm from the airport; online check-in is open, leave by about 1:30."
Base times only on the confirmation or calendar event; if you'd be guessing travel time,
say "leave with buffer" instead of inventing a number. Never include confirmation codes,
seat numbers or booking links that sign someone in.
