# ☼ Weather

If ✿ Today's meetings is on, weather is handled there (home city plus weather at each event's
location; see `today.md`). This file covers the standalone widget for people without a calendar.

```bash
python3 scripts/weather.py --city "{profile.home_city}" --units {weather.units}
```

Put the JSON it prints into `brief.json` as `"weather"`. Units default to Fahrenheit;
`weather.units: c` switches to Celsius. It uses Open-Meteo (free, no
key, no account).

**If the script can't reach the internet** (some cloud sandboxes block outside sites):
1. Use a built-in weather tool or connector if your environment has one.
2. Otherwise leave weather out and say so in your final reply.

Don't scrape weather web pages as a fallback: in testing, a fetched forecast page came
back as a months-old cached copy. A missing weather widget is better than a wrong one.

You may rewrite `tip` to be warmer or more specific to their day (e.g. "Umbrella for
your 6pm supper club"), but never change the numbers. If ➶ Trip mode says they're
away, use the destination city.
