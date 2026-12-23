# ☼ Weather

If ✿ Today's meetings is on, weather is handled there (home city plus weather at each event's
location; see `today.md`). This file covers the standalone widget for people without a calendar.

```bash
python3 scripts/weather.py --city "{profile.home_city}" --lat {lat} --lon {lon} --tz {time zone} --units {weather.units}
```

Put the JSON it prints into `brief.json` as `"weather"`. Units default to Fahrenheit;
`weather.units: c` switches to Celsius. Always pass the
city's coordinates (two decimals is plenty) and time zone; you know them for any city. The script
asks MET Norway (worldwide, free, no key, no account) and falls back to Open-Meteo.

**If the script can't reach the internet** (some cloud sandboxes block outside sites):
1. Use a built-in weather tool or connector if your environment has one.
2. Otherwise leave weather out. In your final reply, say it was blocked and give the user
   the steps below. Only they can change this setting; don't look for a way around it.

**Turning weather on in Claude's cloud** (the user does this once, in a web browser):
1. Open claude.ai/settings/capabilities and make sure **Use the internet while making files** is on.
2. Next to **Allowed websites**, click **Manage**. If it's set to None, choose
   **Standard download sites only**.
3. Under **Add a website**, add `api.met.no`.

This needs a paid plan. On Team and Enterprise plans an admin does it, under Organization
settings > Capabilities. If the task was made in Claude Code instead, the setting is in the
task's own cloud environment: Edit > Cloud environment > settings icon > Network access:
Limited > Allowed domains.

Don't scrape weather web pages as a fallback: in testing, a fetched forecast page came
back as a months-old cached copy. A missing weather widget is better than a wrong one.

You may rewrite `tip` to be warmer or more specific to their day (e.g. "Umbrella for
your 6pm supper club"), but never change the numbers. If ➶ Trip mode says they're
away, use the destination city.
