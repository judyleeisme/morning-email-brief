# ❀ Week ahead (every day)

Every brief looks at the next 5 days (today through four days out) and adds up to 5
short lines, one per day that matters:

- the busiest day (count of events, back-to-backs)
- deadlines or bills due (from Possible action items and calendar)
- evenings that are still open (pair with an event pick if one fits)
- travel days (if Trip mode is on)

Format: `{"week_ahead": {"items": [{"day": "Wed", "text": "Packed: 5 meetings, done by 4pm EST; open evening."}]}}`
`day` is "Today", "Tomorrow", or a short weekday ("Wed"). ≤16 words per line. Any time in
a line carries its zone: "done by 4pm PST". Skip days with nothing useful to say; don't
repeat what Today's meetings already lists.

Birthdays (if that add-on is on) appear in this same section: the renderer merges
`birthdays.items` into the list in day order and marks them ✧. Don't write birthdays
into `week_ahead` yourself.
