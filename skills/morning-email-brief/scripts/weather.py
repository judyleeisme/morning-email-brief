#!/usr/bin/env python3
"""Today's weather for the brief, from Open-Meteo (free, no API key, no account).

Prints one JSON object ready to drop into brief.json as "weather":
    {"city": "New York", "symbol": "☂", "summary": "Rain after 3pm",
     "high": 48, "low": 37, "unit": "°F", "precip_chance": 80, "tip": "Bring an umbrella"}

Usage:
    python3 weather.py --city "New York" [--units f|c]
    python3 weather.py --lat 40.71 --lon -74.01 --city "New York"
    python3 weather.py --city Pasadena --compact              # "☂ 50°" for one event row
    python3 weather.py --fixture sample.json --city Test     # offline testing
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request

GEO = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST = "https://api.open-meteo.com/v1/forecast"

# WMO weather codes → (symbol, words). Monochrome text symbols, never color emoji
# (U+FE0E asks for the text glyph where a symbol also has an emoji form).
V = "\ufe0e"
CODES = [
    ({0}, "☼", "Clear"), ({1, 2}, "☼", "Mostly sunny"), ({3}, "☁" + V, "Overcast"),
    ({45, 48}, "≋", "Foggy"), ({51, 53, 55, 56, 57}, "☂" + V, "Drizzle"),
    ({61, 63, 65, 66, 67, 80, 81, 82}, "☂" + V, "Rain"), ({71, 73, 75, 77, 85, 86}, "❄" + V, "Snow"),
    ({95, 96, 99}, "ϟ", "Thunderstorms"),
]


def describe(code):
    for codes, sym, words in CODES:
        if code in codes:
            return sym, words
    return "☁", "Changeable"


def get_json(url, params):
    with urllib.request.urlopen(f"{url}?{urllib.parse.urlencode(params)}", timeout=15) as r:
        return json.load(r)


def geocode(city):
    res = get_json(GEO, {"name": city, "count": 1}).get("results") or []
    if not res:
        raise SystemExit(f"couldn't find '{city}'")
    return res[0]["latitude"], res[0]["longitude"], res[0].get("timezone", "auto")


def tip_for(high, low, precip, code, unit):
    hot, cold, swing = (86, 41, 18) if unit == "f" else (30, 5, 10)
    if code in {95, 96, 99}:
        return "Storms later; plan indoors"
    if precip >= 50:
        return "Bring an umbrella"
    if any(code in c for c, _, w in CODES if w == "Snow"):
        return "Boots day"
    if low <= cold:
        return "Real coat weather"
    if high - low >= swing:
        return "Dress in layers"
    if high >= hot:
        return "Water and shade"
    return ""


def summarize(daily, hourly, unit):
    code = daily["weather_code"][0]
    sym, words = describe(code)
    high, low = round(daily["temperature_2m_max"][0]), round(daily["temperature_2m_min"][0])
    precip = int(daily.get("precipitation_probability_max", [0])[0] or 0)
    summary = words
    # If it's wet, say when it starts (first daytime hour with ≥50% chance).
    if precip >= 50 and hourly:
        for t, p in zip(hourly["time"][:24], hourly["precipitation_probability"][:24]):
            hour = int(t[11:13])
            if 7 <= hour <= 22 and (p or 0) >= 50:
                h12 = f"{hour % 12 or 12}{'am' if hour < 12 else 'pm'}"
                summary = f"{words} from {h12}"
                break
    return {"symbol": sym, "summary": summary, "high": high, "low": low,
            "unit": "°F" if unit == "f" else "°C", "precip_chance": precip,
            "tip": tip_for(high, low, precip, code, unit)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--city", required=True)
    ap.add_argument("--lat", type=float)
    ap.add_argument("--lon", type=float)
    ap.add_argument("--units", choices=["f", "c"], default="f")
    ap.add_argument("--fixture", help="read a saved Open-Meteo response instead of the network")
    ap.add_argument("--compact", action="store_true",
                    help='print just "☂ 50°" (for an event row in Today\'s meetings)')
    a = ap.parse_args()
    if a.fixture:
        with open(a.fixture, encoding="utf-8") as fh:
            data = json.load(fh)
    else:
        try:
            lat, lon, tz = (a.lat, a.lon, "auto") if a.lat is not None else geocode(a.city)
            data = get_json(FORECAST, {
                "latitude": lat, "longitude": lon, "timezone": tz or "auto", "forecast_days": 1,
                "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
                "hourly": "precipitation_probability",
                "temperature_unit": "fahrenheit" if a.units == "f" else "celsius"})
        except OSError as err:  # no internet, blocked host, or a timeout
            raise SystemExit(f"weather unavailable (couldn't reach Open-Meteo: {err}); leave weather out")
    out = {"city": a.city, **summarize(data["daily"], data.get("hourly"), a.units)}
    if a.compact:
        print(f'{out["symbol"]} {out["high"]}°')
    else:
        print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
