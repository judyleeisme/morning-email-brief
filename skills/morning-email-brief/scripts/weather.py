#!/usr/bin/env python3
"""Today's weather for the brief (free, no API key, no account).

With --lat/--lon it asks MET Norway (worldwide, one site: api.met.no) and Open-Meteo, and
uses whichever answers. With only --city it uses Open-Meteo, which can also look up the city.

Prints one JSON object ready to drop into brief.json as "weather":
    {"city": "New York", "symbol": "☂", "summary": "Rain after 3pm",
     "high": 48, "low": 37, "unit": "°F", "precip_chance": 80, "tip": "Bring an umbrella"}

Usage:
    python3 weather.py --city "New York" [--units f|c]
    python3 weather.py --city "New York" --lat 40.71 --lon -74.01 --tz America/New_York   # best
    python3 weather.py --city Pasadena --compact              # "☂ 50°" for one event row
    python3 weather.py --fixture sample.json --city Test     # offline testing
"""
import argparse
import json
import os
import ssl
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

GEO = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST = "https://api.open-meteo.com/v1/forecast"
MET = "https://api.met.no/weatherapi/locationforecast/2.0/compact"
AGENT = "morning-email-brief/1.0 github.com/judyleeisme/morning-email-brief"  # MET Norway asks apps to say who they are
# MET Norway symbol names -> the WMO codes used below (first match wins)
MET_CODES = [("thunder", 95), ("snow", 73), ("sleet", 73), ("lightrain", 51), ("rain", 63), ("fog", 45),
             ("partlycloudy", 2), ("fair", 1), ("clearsky", 0), ("cloudy", 3)]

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


def tls():
    """Python from python.org on a Mac ships without certificates; borrow the system's."""
    ctx = ssl.create_default_context()
    if not ctx.get_ca_certs() and os.path.exists("/etc/ssl/cert.pem"):
        ctx.load_verify_locations("/etc/ssl/cert.pem")
    return ctx


def get_json(url, params):
    req = urllib.request.Request(f"{url}?{urllib.parse.urlencode(params)}", headers={"User-Agent": AGENT})
    with urllib.request.urlopen(req, timeout=15, context=tls()) as r:
        return json.load(r)


def geocode(city):
    # The lookup only knows plain names, so "Santa Monica, CA" retries as "Santa Monica".
    res = []
    for name in dict.fromkeys((city, city.split(",")[0].strip())):
        res = res or get_json(GEO, {"name": name, "count": 1}).get("results") or []
    if not res:
        raise SystemExit(f"couldn't find '{city}'")
    return res[0]["latitude"], res[0]["longitude"], res[0].get("timezone", "auto")


def met_code(symbol):
    return next((code for name, code in MET_CODES if name in symbol), 3)


def from_met(data, tz, unit, now=None):
    """Turn a MET Norway forecast into the Open-Meteo shape summarize() reads."""
    now = (now or datetime.now(timezone.utc)).astimezone(tz)
    temps, hours, codes = [], {}, []
    for row in data["properties"]["timeseries"]:
        t = datetime.fromisoformat(row["time"].replace("Z", "+00:00")).astimezone(tz)
        if t.date() != now.date():
            continue
        temps.append(row["data"]["instant"]["details"]["air_temperature"])
        step = row["data"].get("next_1_hours") or row["data"].get("next_6_hours")
        if step:
            code = met_code(step["summary"]["symbol_code"])
            wet = step["details"].get("precipitation_amount", 0) >= 0.2
            hours[t.strftime("%Y-%m-%dT%H:%M")] = 100 if wet else 0
            if 7 <= t.hour <= 21:
                codes.append((code, wet))
    if not temps:
        raise ValueError("no forecast for today")
    rain = [c for c, wet in codes if wet]
    # Wet hours decide the day; otherwise use the most common sky.
    sky = [c for c, _ in codes] or [3]
    code = max(rain) if rain else max(sorted(set(sky)), key=sky.count)
    deg = (lambda c: c * 9 / 5 + 32) if unit == "f" else (lambda c: c)
    return ({"weather_code": [code], "temperature_2m_max": [deg(max(temps))], "temperature_2m_min": [deg(min(temps))],
             "precipitation_probability_max": [100 if rain else 0]},
            {"time": list(hours), "precipitation_probability": list(hours.values())})


def tip_for(high, low, precip, code, unit):
    hot, cold, swing = (86, 41, 18) if unit == "f" else (30, 5, 10)
    if code in {95, 96, 99}:
        return "Storms later; plan indoors"
    if any(code in c for c, _, w in CODES if w == "Snow"):
        return "Boots day"
    if precip >= 50:
        return "Bring an umbrella"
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


def zone(a):
    try:
        return ZoneInfo(a.tz)
    except (TypeError, ValueError, KeyError):  # none given, or a name this computer doesn't know
        return timezone(timedelta(hours=round((a.lon or 0) / 15)))


def ask_met(a):
    data = get_json(MET, {"lat": round(a.lat, 4), "lon": round(a.lon, 4)})
    return summarize(*from_met(data, zone(a), a.units), a.units)


def ask_open_meteo(a):
    lat, lon, tz = (a.lat, a.lon, a.tz or "auto") if None not in (a.lat, a.lon) else geocode(a.city)
    data = get_json(FORECAST, {
        "latitude": lat, "longitude": lon, "timezone": tz, "forecast_days": 1,
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "hourly": "precipitation_probability",
        "temperature_unit": "fahrenheit" if a.units == "f" else "celsius"})
    return summarize(data["daily"], data.get("hourly"), a.units)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--city", required=True)
    ap.add_argument("--lat", type=float)
    ap.add_argument("--lon", type=float)
    ap.add_argument("--tz", help="time zone such as America/New_York, so \"today\" is right")
    ap.add_argument("--units", choices=["f", "c"], default="f")
    ap.add_argument("--fixture", help="read a saved Open-Meteo response instead of the network")
    ap.add_argument("--compact", action="store_true",
                    help='print just "☂ 50°" (for an event row in Today\'s meetings)')
    a = ap.parse_args()
    out = None
    if a.fixture:
        with open(a.fixture, encoding="utf-8") as fh:
            data = json.load(fh)
        out = summarize(data["daily"], data.get("hourly"), a.units)
    problems = []
    if out is None:
        has_spot = None not in (a.lat, a.lon)
        sources = [("MET Norway", ask_met), ("Open-Meteo", ask_open_meteo)] if has_spot else [("Open-Meteo", ask_open_meteo)]
        # MET Norway only covers the rest of today. That's fine for a morning brief, but later
        # in the day it would miss the real high and low, so ask Open-Meteo first.
        if has_spot and datetime.now(zone(a)).hour >= 10:
            sources.reverse()
        for name, ask in sources:
            try:
                out = ask(a)
                break
            except (OSError, KeyError, ValueError) as err:  # blocked site, rate limit, timeout
                problems.append(f"{name}: {err}")
    if out is None:
        raise SystemExit(f"weather unavailable ({'; '.join(problems)}); leave weather out. If this is a cloud run, "
                         "the user can allow api.met.no or turn weather off, and --lat, --lon and --tz are needed "
                         "(steps: references/modules/weather.md)")
    out = {"city": a.city, **out}
    if a.compact:
        print(f'{out["symbol"]} {out["high"]}°')
    else:
        print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
