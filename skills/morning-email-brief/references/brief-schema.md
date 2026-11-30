# brief.json schema

`scripts/render_brief.py` reads this file. Leave a key out (or set it to `null`) to
leave that section out of the email. All text is plain text; the renderer escapes it
and only allows http(s)/mailto links.

```json
{
  "theme": "paper | midnight | classic | sage",
  "font": "editorial | modern | clean | bookish (optional; default per palette)",
  "accent": "#RRGGBB (optional custom accent)",
  "date_label": "Mon · Jan 11",
  "date_iso": "2027-01-11",
  "headline": "Good morning, Judy",

  "weather": {"city": "New York", "symbol": "☂︎", "summary": "Rain from 3pm",
              "high": 11, "low": 4, "unit": "°C", "precip_chance": 80, "tip": "Bring an umbrella"},

  "affirmations": ["…", "…", "…"],
  "affirmations_url": "https://… (optional)",

  "today": {
    "tz": "America/New_York",
    "items": [{"time": "9:30 a.m.", "title": "Team standup", "where": "Zoom"},
              {"time": "2 p.m.", "title": "Studio visit", "where": "Hoboken", "weather": "☂︎ 10°"}],
    "trip": "Flight at 4:10pm; online check-in is open. (travel days only)"
  },

  "week_ahead": {"items": [{"day": "Wed", "text": "Packed: 5 meetings; open evening."}]},

  "newsletters": {
    "items": [{"sender": "…", "title": "…", "summary": "…", "url": "https://…", "pick": true,
               "minutes": 6, "also_covered": ["Other Letter"]}],
    "also_in": [{"sender": "…", "subject": "…", "url": "https://…", "skip": false}]
  },

  "inbox": {
    "items": [{"tag": "act|wait|fyi", "who": "…", "what": "…", "url": "https://…"}]
  },

  "birthdays": {"items": [{"who": "Maya", "when": "Today", "note": "optional"}]},

  "events": { "...": "see modules/events.md" },

  "footer": {"signoff": "(optional; default: It's all going to work out even better than you imagined.)", "all_newsletters_url": "https://…"}
}
```

Every time renders with its zone ("7 p.m. EST"): give `tz` as an IANA name on the section or the item.
"Judy" is a placeholder: the headline always uses the reader's own `profile.first_name`.

Keep it spare: no summary pills, no counts, no commentary lines. Section order: masthead (+ weather) → affirmations →
your day → week ahead → newsletters → possible action items → birthdays → events → footer.

Section titles carry one monochrome text symbol each (◷ ✦ ✎ ⌕ ✧ ⚑); never color emoji. The headline and footer carry none.
