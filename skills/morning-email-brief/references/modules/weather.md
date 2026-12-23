# ☼ Weather

**Check `weather.show` first.** If it's `false`, there is no weather in the brief: don't run
the script, leave `weather` out of `brief.json` (and out of event rows), and don't mention it.
If the setting is missing, treat it as `true`.

If ✿ Today's meetings is on, weather is handled there (home city plus weather at each event's
location; see `today.md`). This file covers the standalone widget for people without a calendar.

```bash
python3 scripts/weather.py --city "{profile.home_city}" --lat {lat} --lon {lon} --tz {time zone} --units {weather.units}
```

Put the JSON it prints into `brief.json` as `"weather"`. Units default to Fahrenheit;
`weather.units: c` switches to Celsius. Always pass the
city's coordinates (two decimals is plenty) and time zone; you know them for any city. The script
asks MET Norway and Open-Meteo (both free, no key, no account) and uses whichever answers.

**If the script says weather is unavailable** (Claude's cloud blocks outside sites by default):
1. Use a built-in weather tool or connector if your environment has one.
2. Otherwise leave weather out. In your final reply, say it was blocked and offer both choices:
   the steps below, or "say *turn off weather* and I'll stop checking." Only they can change
   the website setting; don't look for a way around it.

## Turn weather on (once, about a minute)
There is no API key and no account to create. The user only allows one website, in a web browser:
1. Open claude.ai/settings/capabilities and make sure **Use the internet while making files** is on.
2. Next to **Allowed websites**, click **Manage**. If it's set to None, choose
   **Standard download sites only**.
3. Under **Add a website**, type `api.met.no` and add it.
4. Have them say "test my morning brief weather" in a new chat. Run the script for their home city (ask for it if it isn't saved) and show them the result.

This needs a paid plan. On Team and Enterprise plans an admin does it, under Organization
settings > Capabilities. If the task was made in Claude Code instead, the setting is in the
task's own cloud environment: Edit > Cloud environment > settings icon > Network access:
Limited > Allowed domains. If Claude Code runs the brief on their own computer, there is
nothing to turn on.

If Calendar isn't one of their add-ons, also set `components.weather: true` and ask for their home
city if it isn't saved; otherwise weather has nowhere to show.

## Turn weather off
When they say "turn off weather in my morning brief" (or "no weather"), set `weather.show: false` wherever their
settings are saved (see "Where settings live" in `SKILL.md`) and confirm in one line. Everything
else in the brief stays the same. "Turn weather back on" sets it to `true`; if the brief runs in
the cloud, also show the "Turn weather on" steps in case they never allowed the site.

## Good to know
Don't scrape weather web pages as a fallback: in testing, a fetched forecast page came
back as a months-old cached copy. A missing weather widget is better than a wrong one.

You may rewrite `tip` to be warmer or more specific to their day (e.g. "Umbrella for
your 6pm supper club"), but never change the numbers. If ➶ Trip mode says they're
away, use the destination city.
