#!/usr/bin/env python3
"""Render a brief.json into an email-safe HTML body and a plain-text alternative.

Design goals: inline CSS for the whole design (one small <style> block only enlarges
type on wide screens), table layout, no images or web fonts (font stacks fall
back gracefully per email client), well under Gmail's ~102KB clipping limit, and every
piece of user content HTML-escaped.

Usage:
    python3 render_brief.py brief.json [--theme paper|midnight|classic|sage]
                            [--font editorial|modern|clean|bookish] [--layout two|one]
                            [--out-html brief.html] [--out-text brief.txt]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, timedelta
from html import escape
from urllib.parse import urlparse
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

MAX_HTML_BYTES = 90_000
CREDIT_URL = "https://github.com/judyleeisme"
DEFAULT_SIGNOFF = "It's all going to work out even better than you imagined."

# Font stacks: the first face that exists on the reader's device wins.
DIDONE = "'Didot','Bodoni 72','Bodoni MT','Playfair Display',Georgia,serif"
GEOMETRIC = "'Futura','Jost','Century Gothic','Avenir Next',Helvetica,Arial,sans-serif"
HUMANIST = "'Avenir Next','Avenir','Nunito Sans','Segoe UI',Helvetica,Arial,sans-serif"
NEO = "'Helvetica Neue','Inter',Helvetica,Arial,sans-serif"
BOOK = "'Baskerville','Libre Baskerville','Iowan Old Style','Palatino',Georgia,serif"

# Font pairings (headline, body, headline weight). Chosen independently of color.
FONTS = {
    "editorial": dict(head=DIDONE, text=HUMANIST, head_weight="400"),   # fashion magazine
    "modern":    dict(head=GEOMETRIC, text=HUMANIST, head_weight="500"),  # Futura, airy
    "clean":     dict(head=NEO, text=NEO, head_weight="600"),            # everyday Helvetica
    "bookish":   dict(head=BOOK, text=BOOK, head_weight="400"),          # literary serif
}

# ── Themes ───────────────────────────────────────────────────────────────────
THEMES = {
    # Warm paper, oxblood, and periwinkle; fashion-magazine Didone headlines.
    "paper": dict(
        scheme="light only", page="#F3EDE3", card="#FFFDF9", hair="#E7DDCF", dot="#E2D7C7",
        ink="#2A2421", body="#5A4F48", muted="#8A7F76", faint="#B3A698",
        accent="#7A2232", accent_tint="#F7E9EC", on_accent="#FFFDF9",
        cool="#8E9FD8", cool_ink="#46569A", cool_tint="#E9EDFA", chip="#4A3F39",
        font="editorial", radius=18),
    # After-hours: near-black, hot-pink accent, geometric sans headlines.
    "midnight": dict(
        scheme="dark", page="#0B0B0D", card="#151518", hair="#2A2A30", dot="#2F2F36",
        ink="#F5F2ED", body="#C8C3BB", muted="#928D86", faint="#67635E",
        accent="#FF6FB5", accent_tint="#35182A", on_accent="#0B0B0D",
        cool="#9AA9FF", cool_ink="#B7C2FF", cool_tint="#1C2140", chip="#D9D4CC",
        font="modern", radius=14),
    # A tidy everyday email: white, gray, one blue, Helvetica.
    "classic": dict(
        scheme="light only", page="#F6F7F9", card="#FFFFFF", hair="#E3E6EA", dot="#E3E6EA",
        ink="#1F2328", body="#3D444D", muted="#6E7781", faint="#8C959F",
        accent="#0B57D0", accent_tint="#E8F0FE", on_accent="#FFFFFF",
        cool="#5F6368", cool_ink="#3C4043", cool_tint="#F1F3F4", chip="#3C4043",
        font="clean", radius=8),
    # Soft sage and forest green on off-white.
    "sage": dict(
        scheme="light only", page="#EEF1EA", card="#FBFCF8", hair="#DDE3D5", dot="#D5DCCB",
        ink="#1F2A22", body="#4A564D", muted="#7A857C", faint="#A3AC9F",
        accent="#2F5D46", accent_tint="#E3EEE6", on_accent="#FBFCF8",
        cool="#B08A4E", cool_ink="#7A5A28", cool_tint="#F4ECDD", chip="#3A463D",
        font="bookish", radius=16),
}
T: dict = {}

# Section titles carry one monochrome text symbol each (never color emoji).
# U+FE0E asks for the plain text glyph on symbols that also have an emoji form.
TEXT = "\ufe0e"
TITLES = {
    "today": "✿ Today's meetings", "week": "❀ Week ahead",
    "newsletters": "✎ Newsletters", "inbox": "⌕ Possible action items",
    "events": "☆ Events you might be interested in",
}

# Event kinds: marker, chip label (plural), legend label, color role
KINDS = {
    "network":  ("◆", "networking",   "people & networking", "accent"),
    "music":    ("♡", "shows",        "music",               "cool"),
    "culture":  ("✿", "culture",      "arts & culture",      "cool"),
    "learn":    ("✎", "learning",     "talks & workshops",   "neutral"),
    "food":     ("✱", "food & drink", "food & drink",        "neutral"),
    "wellness": ("❀", "wellness",     "wellness",            "neutral"),
    "wildcard": ("★", "wildcards",    "wildcards",           "neutral"),
}
ALIASES = {"room": "network", "show": "music"}  # v1 names
TAGS = {"act": ("ACT", "accent"), "wait": ("WAITING", "neutral"), "fyi": ("FYI", "cool")}


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _mix(a, b, t):
    """Blend color a toward b by t (0..1)."""
    (r1, g1, b1), (r2, g2, b2) = _hex(a), _hex(b)
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in ((r1, r2), (g1, g2), (b1, b2)))


def build_theme(palette: str, font_name: str | None = None, accent: str | None = None) -> dict:
    """Combine a color palette, a font pairing, and an optional custom accent color."""
    t = dict(THEMES[palette])
    t.update(FONTS[font_name or t["font"]])
    if accent:
        if not (accent.startswith("#") and len(accent) == 7):
            raise SystemExit("accent must look like #7A2232")
        dark = t["scheme"] == "dark"
        t["accent"] = accent.upper()
        t["accent_tint"] = _mix(accent, t["card"], 0.78 if dark else 0.88)
        lum = sum(w * v for w, v in zip((0.299, 0.587, 0.114), _hex(accent))) / 255
        t["on_accent"] = "#111111" if lum > 0.6 else "#FFFFFF"
    return t


def tz_abbr(tz: str | None, day: str | None = None) -> str:
    """'America/New_York' + '2027-01-14' -> 'EST' (or 'EDT' in summer). Abbreviations pass through."""
    if not tz:
        return ""
    if "/" not in tz:
        return tz  # already an abbreviation like "PST"
    try:
        d = date.fromisoformat(day) if day else date.today()
        from datetime import datetime
        name = datetime(d.year, d.month, d.day, 12, tzinfo=ZoneInfo(tz)).tzname() or ""
        # Some zones have no letters ("-03", "+0530"): write "GMT-3", "GMT+5:30".
        m = re.fullmatch(r"([+-])(\d\d)(\d\d)?", name)
        return f"GMT{m[1]}{int(m[2])}" + (f":{m[3]}" if m[3] else "") if m else name
    except (ZoneInfoNotFoundError, ValueError):
        return ""


def when(item, default_tz=None, day=None) -> str:
    """Time with its time zone, e.g. '7pm EST'. Every time in the brief carries one."""
    t = item.get("time")
    if not t:
        return ""
    z = tz_abbr(item.get("tz") or default_tz, item.get("date_iso") or day)
    t = re.sub(r"(?<=\d)\s*([ap])\.?\s*m\b\.?", lambda m: m.group(1).lower() + "m", str(t), flags=re.I)
    return f"{t} {z}".strip()


def clock(t) -> int:
    """'9:30am' -> 570, so events on the same day sort by time, not alphabetically."""
    m = re.search(r"(\d{1,2})(?::(\d\d))?\s*([ap])?", str(t or "").lower())
    if not m:
        return 1440  # no time given: last
    h = int(m[1])
    if m[3]:
        h = h % 12 + (12 if m[3] == "p" else 0)
    return h * 60 + int(m[2] or 0)


def event_order(it):
    return str(it.get("date_iso") or ""), clock(it.get("time"))


def kind_of(item) -> str:
    k = ALIASES.get(item.get("kind", "network"), item.get("kind", "network"))
    return k if k in KINDS else "wildcard"


def role_colors(role):
    if role == "accent":
        return T["accent"], T["accent_tint"]
    if role == "cool":
        return T["cool_ink"], T["cool_tint"]
    return T["chip"], T["page"]


def e(text) -> str:
    return escape(str(text if text is not None else ""), quote=True)


def safe_url(url) -> str:
    """Only allow http(s) and mailto links; anything else becomes '#'."""
    url = str(url or "").strip()
    return e(url) if urlparse(url).scheme.lower() in {"http", "https", "mailto"} else "#"


def link(url, text, style) -> str:
    href = safe_url(url)
    if href == "#":  # no usable link: keep the words, drop "open →" and buttons
        return "" if text.endswith("→") else f'<span style="{style}">{text}</span>'
    return f'<a href="{href}" style="{style}">{text}</a>'


def arrow():
    return f"color:{T['accent']};font-weight:600;text-decoration:none;white-space:nowrap;"


def plural(n, word, suffix="s"):
    return f"{n} {word}{'' if n == 1 else suffix}"


def mix(fg, bg, t) -> str:
    """Blend two #RRGGBB colors (t=1 is all fg). Email clients don't do alpha hex."""
    a, b = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (fg, bg))
    return "#" + "".join(f"{round(x * t + y * (1 - t)):02X}" for x, y in zip(a, b))


def font(kind="text"):
    return T["head"] if kind == "head" else T["text"]


# ── Building blocks ──────────────────────────────────────────────────────────
def rule() -> str:
    return (f'<tr><td style="padding:0 36px;"><div style="height:0;line-height:0;'
            f'font-size:0;border-top:1px solid {T["hair"]};"></div></td></tr>')



def section_header(title, right="", top=24) -> str:
    r = min(T["radius"], 12)
    return (f'<tr><td class="sec" style="padding:{top}px 36px 0;"><table role="presentation" width="100%" '
            f'cellpadding="0" cellspacing="0" border="0" style="background:{T["page"]};'
            f'border:1px solid {T["hair"]};border-left:4px solid {T["accent"]};border-radius:{r}px;"><tr>'
            f'<td class="sh" style="padding:10px 16px;font-family:{font("head")};font-weight:{T["head_weight"]};'
            f'font-size:19px;line-height:1.2;color:{T["ink"]};">'
            f'<span style="color:{T["accent"]};">{title[:1]}</span>{title[1:]}</td>'
            f'<td align="right" class="shr" style="padding:10px 16px;font-family:{font()};font-size:11px;font-weight:600;'
            f'letter-spacing:1.6px;text-transform:uppercase;color:{T["muted"]};">{e(right)}</td>'
            f'</tr></table></td></tr>')


def gray_line(text) -> str:
    return (f'<tr><td style="padding:14px 36px 0;font-family:{font()};font-size:14px;'
            f'color:{T["muted"]};">{text}</td></tr>')


def kicker(text, color) -> str:
    return (f'<div style="font-family:{font()};font-size:10.5px;font-weight:700;letter-spacing:1.6px;'
            f'text-transform:uppercase;color:{color};">{text}</div>')


def table(rows_html) -> str:
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            f'{rows_html}</table>')


# ── Sections ─────────────────────────────────────────────────────────────────
def weather_box(b) -> str:
    """A small weather widget for the top-right corner."""
    w = b.get("weather")
    if not w or w.get("high") is None:
        return ""
    unit = w.get("unit") or "°"
    top = " · ".join(x for x in (f'{e(w["low"])}{e(unit)} low' if w.get("low") is not None else "",
                                 e(w.get("city"))) if x)
    lines = [f'<div style="font-size:12px;color:{mix(T["cool_ink"], T["cool_tint"], 0.75)};">{top}</div>'] if top else []
    if w.get("summary"):
        lines.append(f'<div style="font-size:13px;font-weight:600;color:{T["cool_ink"]};padding-top:4px;">{e(w["summary"])}</div>')
    if w.get("tip"):
        lines.append(f'<div style="font-size:12px;color:{T["cool_ink"]};padding-top:1px;">{e(w["tip"])}</div>')
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="background:{T["cool_tint"]};border-radius:{min(T["radius"], 14)}px;">'
            f'<tr><td valign="middle" width="1%" class="wb wt" style="padding:12px 14px;font-family:{font()};'
            f'color:{T["cool_ink"]};white-space:nowrap;">'
            f'<span class="f22" style="font-size:22px;line-height:1;">{e(w.get("symbol"))}</span>'
            f'<span style="font-size:32px;line-height:1;font-weight:600;letter-spacing:-0.5px;">'
            f'&nbsp;{e(w.get("high"))}{e(unit)}</span></td>'
            f'<td valign="middle" class="wb wd" style="padding:12px 14px;font-family:{font()};'
            f'line-height:18px;border-left:1px solid {mix(T["cool"], T["cool_tint"], 0.35)};">'
            + "".join(lines) + '</td></tr></table>')


def today_line(b) -> str:
    try:
        d = date.fromisoformat(b.get("date_iso"))
    except (TypeError, ValueError):
        return ""
    return (f'<div style="font-family:{font()};font-size:15px;line-height:1.5;color:{T["body"]};padding-top:10px;">'
            f'Today is <b style="color:{T["ink"]};">{d.strftime("%A, %B")} {d.day}, {d.year}.</b></div>')


def masthead(b) -> str:
    headline = b.get("headline") or "Good morning"
    size = 30 if len(headline) > 30 else 36
    left = (f'<div style="font-family:{font()};font-size:11px;font-weight:700;letter-spacing:2.6px;'
            f'text-transform:uppercase;color:{T["accent"]};">The Morning Brief</div>'
            f'<div style="font-family:{font("head")};font-weight:{T["head_weight"]};font-size:{size}px;'
            f'line-height:1.12;letter-spacing:-0.3px;color:{T["ink"]};padding-top:14px;">{e(headline)}</div>'
            + today_line(b))
    wide = CARD_W > 700
    box = weather_box(b)
    lw = COL_W if box and wide else CARD_W - 40
    right = (f'<div style="display:inline-block;vertical-align:middle;width:100%;max-width:{lw}px;text-align:left;">'
             + table(f'<tr><td style="padding:16px 18px 0;">{box}</td></tr>') + '</div>') if box else ""
    return (f'<tr><td style="padding:24px 6px 0;font-size:0;text-align:center;">'
            f'<div style="display:inline-block;vertical-align:middle;width:100%;max-width:{lw}px;text-align:left;">'
            + table(f'<tr><td style="padding:0 18px;">{left}</td></tr>') + f'</div>{right}</td></tr>')


def spacer(px, cls="") -> str:
    c = f' class="{cls}"' if cls else ""
    return f'<tr><td{c} style="height:{px}px;line-height:{px}px;font-size:0;">&nbsp;</td></tr>'


def affirmations(b) -> str:
    lines = b.get("affirmations") or []
    if not lines:
        return ""
    body = "".join(
        f'<tr><td valign="top" width="24" style="padding-top:{0 if i == 1 else 8}px;font-family:{font()};'
        f'font-size:12px;line-height:22px;font-weight:700;color:{T["accent"]};">{i}.</td>'
        f'<td valign="top" style="padding-top:{0 if i == 1 else 8}px;font-family:{font("head")};font-size:14px;'
        f'line-height:22px;color:{T["ink"]};">{e(t)}</td></tr>' for i, t in enumerate(lines, 1))
    body = table(body)
    more = ""
    if b.get("affirmations_url"):
        more = (f'<div style="font-family:{font()};font-size:12px;line-height:18px;padding-top:14px;">'
                + link(b["affirmations_url"], "all affirmations&nbsp;→",
                       f"color:{T['accent']};font-weight:600;text-decoration:none;") + "</div>")
    return (f'<tr><td style="padding:20px 36px 0;">' + table(
            f'<tr><td class="abox" style="padding:14px 14px;background:{T["accent_tint"]};'
            f'border-radius:{T["radius"] - 4}px;">' + kicker("Today's affirmations", T["accent"])
            + f'<div style="height:10px;line-height:10px;font-size:0;">&nbsp;</div>{body}{more}</td></tr>') + '</td></tr>')



def today(b) -> str:
    sec = b.get("today")
    if not sec:
        return ""
    items = sec.get("items") or []
    out = [section_header(TITLES["today"])]
    if not items:
        out.append(gray_line("Wide open today."))
    rows = []
    for n, it in enumerate(items):
        border = "" if n == len(items) - 1 else f"border-bottom:1px dotted {T['dot']};"
        extra = f' <span style="color:{T["muted"]};">· {e(it.get("where"))}</span>' if it.get("where") else ""
        if it.get("weather"):
            extra += f' <span style="color:{T["cool_ink"]};white-space:nowrap;">· {e(it["weather"])}</span>'
        rows.append(f'<tr><td valign="top" width="78" style="padding:10px 0;{border}font-family:{font()};'
                    f'font-size:12px;line-height:22px;font-weight:700;color:{T["accent"]};white-space:nowrap;">{e(when(it, sec.get("tz"), b.get("date_iso")))}</td>'
                    f'<td valign="top" style="padding:10px 0;{border}font-family:{font()};font-size:14px;'
                    f'line-height:22px;color:{T["ink"]};">{e(it.get("title"))}{extra}</td></tr>')
    if rows:
        out.append(f'<tr><td style="padding:6px 36px 0;">{table("".join(rows))}</td></tr>')
    for key in ("trip",):
        if sec.get(key):
            color = T["accent"] if key == "trip" else T["muted"]
            prefix = "Travel day: " if key == "trip" else ""
            out.append(f'<tr><td style="padding:10px 36px 0;font-family:{font()};font-size:13px;line-height:1.55;'
                       f'color:{color};">{prefix}{e(sec[key])}</td></tr>')
    return "".join(out)


DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def _day_label(label, ref_wd) -> str:
    """'Tomorrow' is too wide for the day column, so show its weekday."""
    if ref_wd is not None and str(label or "").strip().lower().startswith("tomorrow"):
        return DAYS[(ref_wd + 1) % 7].title()
    return "Tmrw" if str(label or "").strip().lower().startswith("tomorrow") else str(label or "")


def _day_order(label, ref_wd):
    l = str(label or "").strip().lower()
    if l.startswith("today"):
        return 0
    if l.startswith("tomorrow"):
        return 1
    if l[:3] in DAYS:
        return (DAYS.index(l[:3]) - ref_wd) % 7 or 7
    return 8


def week_rows(b):
    """Week-ahead notes plus upcoming birthdays, in day order."""
    rows = [(it.get("day"), it.get("text"), False, it.get("url"))
            for it in (b.get("week_ahead") or {}).get("items") or [] if it.get("text")]
    rows += [(it.get("when") or "Soon", f"{it['who']}'s birthday" + (f" · {it['note']}" if it.get("note") else ""),
              True, None)
             for it in (b.get("birthdays") or {}).get("items") or [] if it.get("who")]
    try:
        ref_wd = date.fromisoformat(b.get("date_iso")).weekday()
    except (TypeError, ValueError):
        ref_wd = None
    rows.sort(key=lambda r: _day_order(r[0], ref_wd or 0))
    return [(_day_label(r[0], ref_wd), *r[1:]) for r in rows]


def week_ahead(b) -> str:
    rows = week_rows(b)
    if not rows:
        return ""
    html = "".join(
        f'<tr><td valign="top" width="48" style="padding:6px 0;font-family:{font()};font-size:11px;'
        f'line-height:22px;font-weight:700;letter-spacing:1.2px;color:{T["accent"]};">{e(str(day or "").upper())}</td>'
        f'<td valign="top" style="padding:6px 0;font-family:{font()};font-size:14px;line-height:22px;'
        f'color:{T["ink"] if bday else T["body"]};">{"✧ " if bday else ""}{e(text)}'
        + (" " + link(url, "open&nbsp;→", arrow()) if url else "") + '</td></tr>'
        for day, text, bday, url in rows)
    return section_header(TITLES["week"]) + f'<tr><td style="padding:10px 36px 0;">{table(html)}</td></tr>'


def nl_meta(it) -> str:
    bits = []
    if it.get("minutes"):
        bits.append(f"{e(it['minutes'])} min read")
    if it.get("also_covered"):
        bits.append("also in " + ", ".join(e(x) for x in it["also_covered"]))
    if not bits:
        return ""
    return (f'<div style="font-family:{font()};font-size:12px;color:{T["faint"]};padding-top:4px;">'
            + " · ".join(bits) + "</div>")


def newsletters(b) -> str:
    sec = b.get("newsletters")
    if sec is None:
        return ""
    items = sorted(sec.get("items") or [], key=lambda x: not x.get("pick"))
    out = [section_header(TITLES["newsletters"])]
    if not items:
        out.append(gray_line("Quiet morning; no new newsletters."))
    for i, it in enumerate(items):
        is_pick = it.get("pick")
        sender = f"Pick of the morning · {e(it.get('sender'))}" if is_pick else e(it.get("sender"))
        divider = ("" if i == len(items) - 1 else
                   f'<div style="height:16px;line-height:16px;font-size:0;border-bottom:1px dotted {T["dot"]};">&nbsp;</div>')
        out.append(
            f'<tr><td style="padding:{16 if i == 0 else 14}px 36px 0;">' + kicker(sender, T["accent"] if is_pick else T["cool"])
            + '<div style="padding-top:4px;">'
            + link(it.get("url"), e(it.get("title")),
                   f"font-family:{font('head')};font-weight:{T['head_weight']};font-size:18px;line-height:1.3;"
                   f"color:{T['ink']};text-decoration:none;")
            + f'</div><div style="font-family:{font()};font-size:14px;line-height:22px;color:{T["body"]};'
            f'padding-top:4px;">{e(it.get("summary"))} ' + link(it.get("url"), "read&nbsp;→", arrow())
            + "</div>" + nl_meta(it) + f'{divider}</td></tr>')
    also = sec.get("also_in") or []
    if also:
        parts = []
        for a in also:
            c = T["faint"] if a.get("skip") else T["body"]
            s = (f'{e(a.get("sender"))}—' + link(a.get("url"), e(a.get("subject")),
                 f"color:{c};text-decoration:none;border-bottom:1px solid {T['dot']};"))
            if a.get("skip"):
                s += f'<span style="color:{T["faint"]};">, skip</span>'
            parts.append(s)
        out.append(f'<tr><td style="padding:14px 36px 0;font-family:{font()};font-size:13px;'
                   f'line-height:1.6;color:{T["muted"]};"><span style="color:{T["faint"]};">Also in:</span> '
                   + "; ".join(parts) + "</td></tr>")
    return "".join(out)


def inbox(b) -> str:
    sec = b.get("inbox")
    if sec is None:
        return ""
    order = {"act": 0, "wait": 1, "fyi": 2}
    items = sorted(sec.get("items") or [], key=lambda x: order.get(x.get("tag"), 3))
    out = [section_header(TITLES["inbox"])]
    if not items:
        out.append(gray_line("Nothing needs you today."))
    for it in items:
        label, role = TAGS.get(it.get("tag"), TAGS["fyi"])
        fg, bg = role_colors(role)
        out.append(
            f'<tr><td style="padding:12px 36px 0;font-family:{font()};font-size:14px;line-height:22px;color:{T["body"]};">'
                f'<span style="font-size:9.5px;font-weight:700;letter-spacing:1px;color:{fg};background:{bg};'
                f'border:1px solid {mix(fg, T["card"], 0.35)};border-radius:5px;padding:2px 5px;white-space:nowrap;">{label}</span>&nbsp; '
                f'<b style="color:{T["ink"]};">{e(it.get("who"))}</b>—{e(it.get("what"))}'
                + (f'<span style="color:{T["muted"]};"> · day {int(it["days_open"])}</span>'
                   if str(it.get("days_open") or "").isdigit() and int(it["days_open"]) > 1 else "")
                + " " + link(it.get("url"), "open&nbsp;→", arrow()) + '</td></tr>')
    still = [s for s in sec.get("still_open") or [] if s.get("who")]
    if still:
        parts = "; ".join(
            link(s.get("url"), e(s.get("who")), f"color:{T['body']};text-decoration:none;border-bottom:1px solid {T['dot']};")
            + (f" ({e(s.get('what'))}, day {int(s['days_open'])})" if str(s.get("days_open") or "").isdigit()
               else (f" ({e(s.get('what'))})" if s.get("what") else ""))
            for s in still)
        out.append(gray_line(f'<span style="font-size:13px;">Still open: {parts}</span>'))
    return "".join(out)


def _band(d: date, ref: date) -> str:
    end_this = ref + timedelta(days=6 - ref.weekday())
    if d <= end_this:
        return "This week"
    if d <= end_this + timedelta(days=7):
        return "Next week"
    return "Later"


def events(b, ref: date) -> str:
    sec = b.get("events")
    if not sec:
        return ""
    items = sorted(sec.get("items") or [], key=event_order)
    out = [section_header(TITLES["events"], sec.get("city") or "")]
    bands: dict[str, list] = {}
    for it in items:
        try:
            d = date.fromisoformat(it["date_iso"])
        except (KeyError, TypeError, ValueError):
            continue
        bands.setdefault(_band(d, ref), []).append((d, it))
    for label in ("This week", "Next week", "Later"):
        rows = bands.get(label)
        if not rows:
            continue
        out.append(f'<tr><td style="padding:20px 36px 0;"><div style="font-family:{font()};font-size:10.5px;'
                   f'font-weight:700;letter-spacing:2px;text-transform:uppercase;color:{T["accent"]};'
                   f'border-bottom:1px solid {T["hair"]};padding-bottom:6px;">{label}</div></td></tr>')
        trs = []
        for n, (d, it) in enumerate(rows):
            border = "" if n == len(rows) - 1 else f"border-bottom:1px dotted {T['dot']};"
            top_lbl = (d.strftime("%a") if label != "Later" else d.strftime("%b")).upper()
            meta = " · ".join(e(x) for x in (when(it, sec.get("tz")), it.get("venue"), it.get("area")) if x)
            if it.get("source"):
                meta += f' · <span style="color:{T["cool_ink"]};">{e(it["source"])}</span>'
            if it.get("conflict"):
                meta += f'<span style="color:{T["accent"]};"> · clashes with your calendar</span>'
            elif it.get("open"):
                meta += f'<span style="color:{T["cool_ink"]};"> · ✓ open evening</span>'
            room = (f'<div style="font-size:12.5px;line-height:1.45;color:{T["body"]};padding-top:2px;">'
                    f'<b style="color:{T["accent"]};font-weight:700;">Who’s there:</b> {e(it.get("room"))}</div>'
                    if it.get("room") else "")
            action = e(it.get("action") or "Info")
            btn = (f"font-family:{font()};font-size:11px;font-weight:700;color:{T['accent']};"
                   f"border:1px solid {T['accent']};border-radius:999px;padding:3px 8px;"
                   f"text-decoration:none;white-space:nowrap;")
            trs.append(
                f'<tr><td valign="top" width="30" style="padding:11px 0;font-family:{font()};">'
                f'<div style="font-size:9.5px;font-weight:700;letter-spacing:1.2px;color:{T["muted"]};">{top_lbl}</div>'
                f'<div style="font-family:{font("head")};font-size:22px;line-height:1.05;color:{T["ink"]};">{d.day}</div></td>'
                f'<td width="8"></td>'
                f'<td valign="top" style="padding:11px 0;{border}font-family:{font()};">'
                + link(it.get("url"), e(it.get("name")),
                       f"font-family:{font('head')};font-weight:{T['head_weight']};font-size:16px;line-height:1.3;"
                       f"color:{T['ink']};text-decoration:none;")
                + f'<div style="font-size:12.5px;line-height:1.45;color:{T["muted"]};padding-top:2px;">{meta}</div>{room}</td>'
                f'<td valign="top" width="72" align="right" style="padding:13px 0 0;{border}">'
                + link(it.get("url"), f"{action}&nbsp;→", btn) + "</td></tr>")
        out.append(f'<tr><td style="padding:0 36px;">{table("".join(trs))}</td></tr>')
    ongoing = sec.get("ongoing") or []
    if ongoing:
        parts = "; ".join(link(o.get("url"), e(o.get("name")),
                               f"color:{T['ink']};text-decoration:none;border-bottom:1px solid {T['dot']};")
                          + f' <span style="color:{T["muted"]};">({e(o.get("venue"))}, thru {e(o.get("until"))})</span>'
                          for o in ongoing)
        out.append(f'<tr><td style="padding:14px 36px 0;font-family:{font()};font-size:13px;line-height:1.6;'
                   f'color:{T["body"]};"><span style="font-size:10.5px;font-weight:700;letter-spacing:1.6px;'
                   f'text-transform:uppercase;color:{T["cool_ink"]};">Ongoing</span>&nbsp; {parts}</td></tr>')
    if sec.get("notice"):  # only when something needs the reader, e.g. "Sign back into Spotify"
        out.append(f'<tr><td style="padding:16px 36px 0;font-family:{font()};font-size:12.5px;line-height:1.6;'
                   f'color:{T["accent"]};">{e(sec["notice"])}</td></tr>')
    return "".join(out)


def footer(b) -> str:
    f = b.get("footer") or {}
    bits = []
    if f.get("all_newsletters_url"):
        bits.append(link(f["all_newsletters_url"], "All newsletters",
                         f"color:{T['muted']};text-decoration:none;border-bottom:1px solid {T['dot']};"))
    bits.append("Template built by " + link(CREDIT_URL, "@judyleeisme",
                f"color:{T['muted']};text-decoration:none;border-bottom:1px solid {T['dot']};"))
    signoff = e(f.get("signoff") or DEFAULT_SIGNOFF)
    return (f'<tr><td style="padding:40px 36px 34px;" align="center">'
            f'<div style="width:40px;height:0;line-height:0;font-size:0;border-top:1px solid {T["hair"]};"></div>'
            f'<div class="so" style="font-family:{font("head")};font-size:16px;line-height:1.6;color:{T["muted"]};'
            f'padding-top:16px;">{signoff}</div>'
            f'<div style="font-family:{font()};font-size:11.5px;line-height:1.7;color:{T["faint"]};padding-top:10px;">'
            + " &nbsp;·&nbsp; ".join(bits) + "</div></td></tr>")


def preheader(b) -> str:
    parts = []
    w = b.get("weather")
    if w:
        parts.append(f"{w.get('high')}{w.get('unit', '°')} {w.get('summary') or ''}".strip())
    parts.append(plural(len((b.get("newsletters") or {}).get("items") or []), "newsletter"))
    parts.append(plural(len((b.get("inbox") or {}).get("items") or []), "possible action item"))
    k = len((b.get("events") or {}).get("items") or [])
    if k:
        parts.append(plural(k, "thing") + " to do")
    return " · ".join(parts)


LAYOUT, CARD_W, COL_W = "two", 880, 420


def _column(parts, width=None) -> str:
    """One column of a two-column layout: a fluid block that stacks on phones."""
    inner = re.sub(r"(padding:[^;\"]*?)36px", r"\g<1>18px", "".join(parts))
    return (f'<div style="display:inline-block;vertical-align:top;width:100%;max-width:{width or COL_W}px;text-align:left;">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            f'{inner}</table></div>')


# Many senders (including Gmail's API connector) strip <style>, class names, and CSS
# backgrounds. So the compact phone design is written inline, colors also use the
# bgcolor attribute, and the <style> block only makes type larger on wide screens.
SMALL = {"36": 24, "32": 24, "30": 22, "22": 18, "19": 15, "18": 15, "16": 14,
         "15": 13, "14": 13, "13": 12, "12.5": 12, "12": 11.5, "11.5": 11}
PAD = {"36": 16, "18": 10}
WIDE_CSS = ("@media only screen and (min-width:900px){"
            + "".join(f".f{k.replace('.', '_')}{{font-size:{k}px!important}}" for k in SMALL)
            + ".l22{line-height:22px!important}}")


def _email_safe(html: str) -> str:
    """Write compact sizes inline and mirror CSS backgrounds into bgcolor."""
    def tag(m):
        el, attrs, style = m.group(1), m.group(2), m.group(3)
        cls = []
        fs = re.search(r"font-size:([0-9.]+)px", style)
        if fs and fs.group(1) in SMALL:
            cls.append("f" + fs.group(1).replace(".", "_"))
            style = style.replace(fs.group(0), f"font-size:{SMALL[fs.group(1)]}px", 1)
        style = re.sub(r"^(padding:\S+ )(36|18)px", lambda p: f"{p.group(1)}{PAD[p.group(2)]}px", style)
        if "line-height:22px" in style:
            cls.append("l22")
            style = style.replace("line-height:22px", "line-height:19px")
        bg = re.search(r"background:(#[0-9A-Fa-f]{6})", style)
        if bg and el in {"table", "td"} and "bgcolor=" not in attrs:
            attrs += f' bgcolor="{bg.group(1)}"'
        attrs = re.sub(r' class="[^"]*"', "", attrs)
        if cls:
            attrs += f' class="{" ".join(cls)}"'
        return f'<{el}{attrs} style="{style}"'
    return re.sub(r'<(div|td|span|a|table)((?: [a-z-]+="[^"]*")*) style="([^"]*)"', tag, html)


def render_html(b: dict, ref: date) -> str:
    if LAYOUT == "two":
        left = [x for x in (affirmations(b), today(b), week_ahead(b)) if x]
        right = [x for x in (inbox(b), newsletters(b)) if x]
        cols = (f'<tr><td style="padding:0 6px;font-size:0;text-align:center;">{_column(left)}{_column(right)}</td></tr>')
        ev = events(b, ref)
        if ev:
            ev = f'<tr><td style="padding:0 6px;font-size:0;text-align:center;">{_column([ev], CARD_W - 40)}</td></tr>'
        rows = [masthead(b), spacer(18, "gap"), rule(), cols, ev, footer(b)]
    else:
        sections = [affirmations(b), today(b), week_ahead(b), inbox(b), newsletters(b), events(b, ref)]
        rows = [masthead(b), spacer(28, "gap"), rule()] + sections + [footer(b)]
    return (
        '<!DOCTYPE html><html><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<meta name="color-scheme" content="{T["scheme"]}"><meta name="supported-color-schemes" content="{T["scheme"]}">'
        f'<title>Morning brief</title><style>{WIDE_CSS}</style></head><body style="margin:0;padding:0;background:{T["page"]};'
        '-webkit-text-size-adjust:100%;">'
        f'<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:{T["page"]};">{e(preheader(b))}</div>'
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{T["page"]}" '
        f'style="background:{T["page"]};"><tr><td align="center" style="padding:10px 4px 24px;">'
        f'<table role="presentation" width="{CARD_W}" cellpadding="0" cellspacing="0" border="0" bgcolor="{T["card"]}" '
        f'style="width:100%;max-width:{CARD_W}px;background:{T["card"]};border:1px solid {T["hair"]};'
        f'border-radius:{T["radius"]}px;">' + _email_safe("".join(rows)) + "</table></td></tr></table></body></html>")


def _join(sep, *parts) -> str:
    return sep.join(str(x) for x in parts if x not in (None, ""))


def _still_text(s) -> str:
    """One 'still open' item for the plain-text version: Who (what, day N) URL."""
    days = f"day {s['days_open']}" if str(s.get("days_open") or "").isdigit() else ""
    detail = _join(", ", s.get("what"), days)
    return _join(" ", s.get("who"), f"({detail})" if detail else "", s.get("url"))


def render_text(b: dict) -> str:
    L = ["THE MORNING BRIEF", b.get("headline") or "Good morning"]
    try:
        d = date.fromisoformat(b.get("date_iso"))
        L.append(f"Today is {d.strftime('%A, %B')} {d.day}, {d.year}.")
    except (TypeError, ValueError):
        pass
    w = b.get("weather")
    if w and w.get("high") is not None:
        unit = w.get("unit") or "°"
        temps = f"{w['high']}{unit}" + (f" / {w['low']}{unit}" if w.get("low") is not None else "")
        L.append(_join(" · ", _join(" ", w.get("symbol"), temps, f"in {w['city']}" if w.get("city") else ""),
                       w.get("summary"), w.get("tip")))
    L.append("")
    if b.get("affirmations"):
        L += ["Today's affirmations"] + [f"{i}. {t}" for i, t in enumerate(b["affirmations"], 1)] + [""]
    if b.get("today"):
        L.append("Today's meetings")
        items = b["today"].get("items") or []
        L += [_join(" · ", when(i, b["today"].get("tz"), b.get("date_iso")), i.get("title"),
                    i.get("where"), i.get("weather")) for i in items]
        if not items:
            L.append("Wide open today.")
        if b["today"].get("trip"):
            L.append(f"Travel day: {b['today']['trip']}")
        L.append("")
    if week_rows(b):
        L += ["Week ahead"] + [_join(" ", _join(": ", day, text), url) for day, text, _, url in week_rows(b)] + [""]
    if b.get("inbox") is not None:
        L.append("Possible action items")
        items = b["inbox"].get("items") or []
        for it in items:
            days = f"(day {it['days_open']})" if str(it.get("days_open") or "").isdigit() and int(it["days_open"]) > 1 else ""
            L.append(_join(" ", f"[{TAGS.get(it.get('tag'), TAGS['fyi'])[0]}]",
                           _join("—", it.get("who"), it.get("what")), days, it.get("url")))
        if not items:
            L.append("Nothing needs you today.")
        still = [s for s in b["inbox"].get("still_open") or [] if s.get("who")]
        if still:
            L.append("Still open: " + "; ".join(_still_text(x) for x in still))
        L.append("")
    if b.get("newsletters") is not None:
        L.append("Newsletters")
        items = sorted(b["newsletters"].get("items") or [], key=lambda x: not x.get("pick"))
        for it in items:
            L.append(_join("\n  ", ("[Pick] " if it.get("pick") else "") + _join(": ", it.get("sender"), it.get("title")),
                           it.get("summary") or it.get("tldr"), it.get("url")))
        if not items:
            L.append("Quiet morning; no new newsletters.")
        for a in b["newsletters"].get("also_in") or []:
            L.append("Also in: " + _join(" ", _join("—", a.get("sender"), a.get("subject")), a.get("url")))
        L.append("")
    if b.get("events") and (b["events"].get("items") or b["events"].get("ongoing") or b["events"].get("notice")):
        L.append(_join(" · ", "Events you might be interested in", b["events"].get("city")))
        for it in sorted(b["events"].get("items") or [], key=event_order):
            L.append(_join(" · ", it.get("date_iso"), when(it, b["events"].get("tz")), it.get("name"),
                           it.get("venue"), "clashes with your calendar" if it.get("conflict") else "open evening" if it.get("open") else "",
                           it.get("room"), it.get("url")))
        for o in b["events"].get("ongoing") or []:
            L.append(_join(" · ", f"Ongoing: {o.get('name')}", o.get("venue"),
                           f"thru {o['until']}" if o.get("until") else "", o.get("url")))
        if b["events"].get("notice"):
            L.append(str(b["events"]["notice"]))
        L.append("")
    L.append((b.get("footer") or {}).get("signoff") or DEFAULT_SIGNOFF)
    L.append(f"Template built by @judyleeisme · {CREDIT_URL}")
    return "\n".join(L)


def _known(b, key, allowed, default):
    value = str(b.get(key) or "").strip().lower()
    if value and value not in allowed:
        print(f"warning: unknown {key} {value!r}; using the default.", file=sys.stderr)
    return value if value in allowed else default


def main() -> int:
    global T, LAYOUT, CARD_W
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("brief")
    ap.add_argument("--theme", choices=sorted(THEMES), help="color palette (default paper)")
    ap.add_argument("--font", choices=sorted(FONTS), help="font pairing (default: the palette's own)")
    ap.add_argument("--accent", help="custom accent color as #RRGGBB (overrides the palette's)")
    ap.add_argument("--layout", choices=["one", "two"], help="two columns that stack on phones (default), or one column")
    ap.add_argument("--out-html", default="brief.html")
    ap.add_argument("--out-text", default="brief.txt")
    ap.add_argument("--today", help="YYYY-MM-DD, for date bands (default: the brief's date_iso, else today)")
    a = ap.parse_args()
    with open(a.brief, encoding="utf-8") as fh:
        b = json.load(fh)
    # A typo in the settings shouldn't cost anyone their morning email: warn and use the default.
    theme = a.theme or _known(b, "theme", THEMES, "paper")
    fnt = a.font or _known(b, "font", FONTS, None)
    accent = a.accent or b.get("accent")
    if accent and not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(accent)):
        print(f"warning: accent {accent!r} should look like #7A2232; using the palette's color.", file=sys.stderr)
        accent = None
    T = build_theme(theme, fnt, accent)
    LAYOUT = a.layout or _known(b, "layout", ("one", "two"), "two")
    CARD_W = 880 if LAYOUT == "two" else 600
    try:
        ref = date.fromisoformat(a.today or b.get("date_iso"))
    except (TypeError, ValueError):
        ref = date.today()
    html = render_html(b, ref)
    size = len(html.encode("utf-8"))
    if size > MAX_HTML_BYTES:
        print(f"warning: HTML is {size:,} bytes; Gmail clips around 102KB. Trim items.", file=sys.stderr)
    with open(a.out_html, "w", encoding="utf-8") as fh:
        fh.write(html)
    with open(a.out_text, "w", encoding="utf-8") as fh:
        fh.write(render_text(b))
    print(f"wrote {a.out_html} ({size:,} bytes) and {a.out_text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
