# brief.json schema

`scripts/render_brief.py` reads this file. Leave a key out (or set it to `null`) to
leave that section out of the email. All text is plain text; the renderer escapes it
and only allows http(s)/mailto links.

```json
{
  "theme": "paper | midnight | classic | sage",
  "font": "editorial | modern | clean | bookish (optional; default per palette)",
  "accent": "#RRGGBB (optional custom accent)",
  "layout": "two | one (optional; default two)",
  "date_iso": "2027-01-11",
  "headline": "Good morning, Judy",

  "weather": {"city": "New York", "symbol": "☂︎", "summary": "Rain from 3pm",
              "high": 52, "low": 39, "unit": "°F", "precip_chance": 80, "tip": "Bring an umbrella"},

  "affirmations": ["…", "…", "…"],
  "affirmations_url": "https://… (optional)",

  "today": {
    "tz": "America/New_York",
    "items": [{"time": "9:30am", "title": "Team standup", "where": "Zoom"},
              {"time": "3pm", "title": "Studio visit", "where": "Hoboken", "weather": "☂︎ 50°"}],
    "trip": "Flight at 4:10pm; online check-in is open. (travel days only)"
  },

  "week_ahead": {"items": [{"day": "Wed", "text": "Packed: 5 meetings, done by 4pm EST; open evening."},
                           {"day": "Thu", "text": "Essay contest entries due.", "url": "https://… (optional)"}]},

  "newsletters": {
    "items": [{"sender": "…", "title": "…", "summary": "…", "url": "https://…", "pick": true,
               "minutes": 6, "also_covered": ["Other Letter"]}],
    "also_in": [{"sender": "…", "subject": "…", "url": "https://…", "skip": false}]
  },

  "inbox": {
    "items": [{"tag": "act|wait|fyi", "who": "…", "what": "…", "url": "https://…", "days_open": 3}],
    "still_open": [{"who": "…", "what": "…", "days_open": 6, "url": "https://…"}]
  },

  "birthdays": {"items": [{"who": "Maya Chen", "when": "Today", "note": "optional"}]},

  "events": { "...": "see modules/events.md" },

  "footer": {"signoff": "(optional; default: It's all going to work out even better than you imagined.)", "all_newsletters_url": "https://…"}
}
```

Every time renders with its zone ("7pm EST"): give `tz` as an IANA name on the section or the item.
`date_iso` is required: it writes the "Today is Monday, January 11, 2027." line and sorts the week.
"Judy" is a placeholder: the headline always uses the reader's own `profile.first_name`.

Keep it spare: no summary pills, no counts, no commentary lines. Section order: masthead
(greeting, date, weather widget) → affirmations → today's meetings → week ahead (birthdays
are merged in, marked ✧, in day order) → possible action items → newsletters → events → footer.
In the two-column layout the first three sit on the left and the next two on the right;
on phones everything stacks in that same order.

Section titles carry one monochrome text symbol each (✿ ❀ ⌕ ✎ ☆); never color emoji. The headline and footer carry none.
