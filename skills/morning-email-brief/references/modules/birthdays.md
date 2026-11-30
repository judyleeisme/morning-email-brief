# ✧ Birthdays (optional; shown inside ❀ Week ahead)

Birthdays today and in the next `birthdays.days_ahead` days (default 3), from:
- the user's contacts (if a contacts connector is available), and
- the calendar's birthdays calendar (Google Calendar has one built in), and
- any all-day calendar event named like "Maya's birthday" or "Bday: Maya".

Use each person's **full name** (first and last) as it appears on the calendar event or
in their contact card; if only a first name is available, use that.

Output, soonest first, at most 4:
`{"birthdays": {"items": [{"who": "Maya Chen", "when": "Today"}, {"who": "Chris Okafor", "when": "Thu"}]}}`

The renderer lists each one in the Week ahead section as "✧ Maya Chen's birthday", on its
day. `when` is "Today", "Tomorrow", or a short weekday. Add an optional short `note` only if
the user wrote one on the event (e.g. "turning 30"). Never draft or send messages for them.
