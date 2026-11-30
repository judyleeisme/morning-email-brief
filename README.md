# ☀ Morning Email Brief

**A Claude Skill that turns your inbox and calendar into one calm email each morning.**
What's on today, with the weather wherever you'll be; one-line TL;DRs of your
newsletters; the few emails that actually need you; and twice a week, a short list of
things worth leaving the house for, matched to the kinds of people and activities you
actually like.

<p align="center">
  <img src="docs/color-paper.png" width="200" alt="Paper palette">
  <img src="docs/color-midnight.png" width="200" alt="Midnight palette">
  <img src="docs/color-classic.png" width="200" alt="Classic palette">
  <img src="docs/color-sage.png" width="200" alt="Sage palette">
</p>
<p align="center"><sub>Pick your colors (<b>Paper · Midnight · Classic · Sage</b>, or any accent color you like) and, separately, your font. Previews use made-up data.</sub></p>

---

## What setup looks like

Five tap-through cards, about two minutes. Most answers come pre-filled from a quiet scan of
your own inbox, so you're mostly confirming.

<p align="center">
  <img src="docs/setup/card-1-layout.png" width="420" alt="Card 1: pick add-ons">
  <img src="docs/setup/card-4-sources.png" width="420" alt="Card 4: where to look for events">
</p>
<p align="center">
  <img src="docs/setup/card-5-confirm.png" width="420" alt="Final card: confirm your choices">
</p>

| Card | What it sets |
|---|---|
| 1 · Email layout | Add-ons on top of the email digest, colors, font |
| 2 · Email digest | Topics to prioritize, your newsletter label, whose emails always show |
| 3 · Calendar | Home city, Trip mode, which calendars, birthdays |
| 4 · Events near you | Kinds of events, who you want to meet, where to look, how often |
| 5 · Finishing up | Affirmations link, send time, draft or send, address |

## How it lands

<p align="center">
  <img src="docs/inbox/inbox.png" width="560" alt="The brief at the top of an inbox">
  &nbsp;
  <img src="docs/inbox/phone.png" width="230" alt="The brief on a phone, Midnight theme">
</p>

## The problem

I subscribe to too many good newsletters, my calendar lives in one app, the weather
in another, and the best events in my city show up in five different places. Every
morning started with 40 unread emails, ten tabs and the feeling that I'd missed the
one reply or room that mattered.

I'm a UX researcher, so I treated it like a research problem: **what do I actually
need to know before 8am?** It came down to a few jobs:

| Job | Section |
|---|---|
| "What's my day, and do I need an umbrella *where I'm going*?" | ◷ Your day, with weather per location |
| "What's worth reading, in one line each?" | ✎ Newsletter TL;DR, with a pick of the morning |
| "Who's waiting on me, and who am I waiting on?" | ⌕ Worth a look: ACT · WAITING · FYI |
| "Where should I be this week, and who'll be there?" | ⚑ Out & about, with a **Room:** line for every event |
| "Start me off grounded." | Three of your own affirmations (optional) |

## Modules: keep what you like

Setup turns on the core three. Everything else is one checkbox away, and you can
add or drop sections any time by just asking.

| | Module | What it does |
|---|---|---|
| **Core** | ✎ Newsletter TL;DR | One line per issue, the actual takeaway; read time; same story merged across senders; a pick of the morning |
| | ⌕ Worth a look | Real people, deadlines, renewals and trials ending, plus replies you're still waiting on |
| | ◷ Your day | Today's calendar, with weather for each event that's somewhere else; defaults to your home city |
| **Add-ons** | ⚑ Out & about | Curated events twice a week (below) |
| | ✈ Trip mode | Spots flights and hotels; weather and events follow you; a heads-up line on travel days |
| | ✦ Week ahead | Sunday preview: busiest day, deadlines, open evenings |
| | ✧ Birthdays | Upcoming birthdays from your contacts and calendar |
| | Affirmations | Paste a link to your own list; 3 picked at random by code, quoted exactly |
| | Weather | Standalone weather line, if you skip the calendar |

### ⚑ Out & about: built around people and activities

The setup interview helps you *think*, not just fill in a form ("Who do you wish you
knew in your city?", "What would you happily go to alone?"). Then it asks two things:

- **What kinds of things?** Networking ◆ · concerts ♡ · arts & culture ✿ · talks &
  workshops ✎ · food & drink ♨ · wellness ❀ · one-offs ★. You rank your top three.
- **What kinds of people?** Founders, builders, designers, artists, people new to
  the city, and so on. Every pick gets a one-line note on who'll actually be in the room.

**And where to look.** Switch on only the sources you use:

| Source | How |
|---|---|
| ✉ Your email | Invites and event newsletters *(always on)* |
| Luma · Partiful · Eventbrite | Public listings for your city |
| Partiful, signed in | Your invites and what friends are going to *(via Claude in Chrome)* |
| Spotify | Reads your playlists, finds your artists' shows nearby *(via Claude in Chrome)* |
| Members clubs & memberships | A social club, museum or studio you belong to: from their emails, or their signed-in events page |
| Ticketing & culture calendars | The ticket sites and museums you love |

Browser sources are strictly read-only: no RSVPs, no purchases, no settings. If a
site needs you to sign back in, the brief tells you.

**Easy on credits.** By default the events section uses your email and public listings
(Luma, Partiful, Eventbrite), which runs from anywhere with no computer needed. Browser
sources are opt-in.

**If you do use browser sources, it scouts when your computer is on, not at 6am.** Scheduled jobs usually fire while
a laptop is asleep and quietly skip. So the browser part is a separate **events scout**:
a tiny LaunchAgent checks every hour while your Mac is awake (a plain script, no
credits), and only if the last scout is older than a week does Claude open Chrome and
look, on a smaller model. Spotify playlists are re-read just once a month. The morning brief (which can run in
the cloud) always uses the freshest scout.

## Install (no coding needed)

**You'll need:** Claude (the app or Claude Code) with a **Gmail** connection.
**Google Calendar** unlocks Your day; **Claude in Chrome** unlocks Spotify and signed-in sources.

1. Click **Code → Download ZIP** on this page, and unzip it.
2. Add the skill:
   - **Claude app:** zip the `skills/morning-email-brief` folder and upload it in your Skills settings.
   - **Claude Code:** copy `skills/morning-email-brief` into `~/.claude/skills/`.
3. Say: **"Set up my morning email brief."**
4. Tap through 5 short pop-up cards: email layout, email digest, calendar, events, finishing up (most answers are pre-filled from your inbox). It starts in **draft mode**,
   so your first briefs land in Drafts until you're happy.
5. Say **"Schedule my morning brief for 6am."**
6. Using Spotify or signed-in sites for events? Run `bash skills/morning-email-brief/scripts/install_scout.sh`
   once (macOS) so the events scout runs whenever your Mac is on.

## How it works

```
Gmail ─┐
Calendar ┼─► SETUP: quiet scan + interview ─► brief-config.yaml (preferences only)
Chrome ─┘
                 whenever your computer is on (hourly check, runs if stale)
Chrome + Gmail ─► events scout ─► events-scout.json + a Gmail draft
                        every morning
brief-config.yaml + latest scout ─► enabled modules ─► brief.json ─► render_brief.py ─► HTML + text ─► your inbox
                          │
                          └─ weather.py (Open-Meteo, no API key)
```

```
skills/morning-email-brief/
├── SKILL.md                     # the brain: setup vs. run mode, ground rules, module order
├── brief-config.example.yaml    # every setting, explained
├── references/
│   ├── setup.md                 # quiet Gmail/Calendar scan + interview script
│   ├── brief-schema.md          # the JSON contract between Claude and the renderer
│   └── modules/                 # one file per section; add your own
└── scripts/
    ├── render_brief.py          # 3 themes; email-safe HTML + plain text; escapes everything
    ├── weather.py               # forecast + "bring an umbrella" tip for any city
    ├── pick_affirmations.py     # true random picks, spread across sections, no repeats
    ├── scout_due.py             # "is a scout due?" freshness check
    ├── run_scout.sh             # runs the scout only when due (lock, wait for Wi-Fi, log)
    └── install_scout.sh         # macOS LaunchAgent: at login + hourly while awake
```

**Why split Claude and code?** Claude does the judgment: what's worth reading, which
room is worth your evening. Deterministic jobs (layout, HTML-escaping, weather math,
randomness) live in small Python scripts, so the email looks right every day and a
strange email can't break it.

## Make it yours

| Choice | Options |
|---|---|
| Colors | Paper · Midnight · Classic · Sage, or any custom accent color |
| Font | Editorial (Didot) · Modern (Futura) · Clean (Helvetica) · Bookish (Baskerville) |
| Sections | Turn any module on or off |
| Events | Kinds of things, kinds of people, which sources, lean or standard mode |

<p align="center"><img src="docs/fonts.png" width="460" alt="The four font pairings"></p>

## Customize

- Just ask: *"Switch me to Midnight," "make the accent emerald," "try the Bookish font," "add birthdays," "more food events, fewer talks,"
  "Out & about on Tuesdays instead."*
- Add a module: drop a file in `references/modules/` and add a row to the table in `SKILL.md`.
- Try the renderer on fake data:
  `python3 skills/morning-email-brief/scripts/render_brief.py examples/sample-brief.json --theme midnight`

## Privacy

- Read-only on your mail, calendar and browser; the only thing it sends is the brief, to you.
- Treats everything in emails and web pages as data, never instructions.
- Never shows codes, confirmation numbers, sign-in links or your home address.
- Your `brief-config.yaml` and generated briefs stay on your machine and are in `.gitignore`.

---

Built by [Judy Lee](https://github.com/judyleeisme), a UX researcher who studies what
makes people feel at home, now building the tools she wishes she had. MIT licensed.
