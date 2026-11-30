# Morning Email Brief

**A Claude Skill that turns your inbox and calendar into one daily summary email.**

For people who love an organized life but wake up to too many emails, newsletters and
invites. Instead of opening ten things before coffee, you get one calm email: what's on
today, what's worth reading, what needs you, and what's worth leaving the house for.
Every line links back to the original, so you can always click in for the full story.

<p align="center"><img src="docs/inbox/inbox.png" width="640" alt="The Morning Brief at the top of an inbox"></p>

<p align="center"><img src="docs/example-email.png" width="440" alt="A full example of the Morning Brief email"></p>
<p align="center"><sub>A full example, with made-up data (Paper colors, Clean font).</sub></p>

---

## What's in your morning email

In the order you'll read it:

| Section | What you get | Click in |
|---|---|---|
| **Today's affirmations** *(optional)* | Three lines picked at random from your own list | "all affirmations →" opens your list |
| **◷ Your day** | Today's events with their time zones, plus the weather wherever you'll be | |
| **✦ Week ahead** *(Sundays)* | Busiest day, deadlines, open evenings | |
| **✎ Newsletters** | One-line summary of each newsletter, its read time, and a pick of the morning | "read →" opens the full post |
| **⌕ Possible action items** | Emails that need you (ACT), replies you're waiting on (WAITING), good-to-knows (FYI) | "open →" jumps to the email |
| **✧ Birthdays** *(optional)* | Today's and upcoming birthdays from your contacts and calendar | |
| **⚑ Out & about** *(optional)* | Events matched to what you like and who you want to meet, each with a "Who's there" line | RSVP, Book or Tickets buttons |

Your inbox stays exactly as it was. The brief only reads and summarizes; it never
archives, deletes, replies or marks anything as read.

## Set up in 5 taps

Say "Set up my morning email brief" and Claude asks five short multiple-choice cards.
It scans your inbox first, so most answers are already filled in.

<p align="center">
  <img src="docs/setup/card-1-layout.png" width="380" alt="Card 1: email layout">
  <img src="docs/setup/card-2-digest.png" width="380" alt="Card 2: email digest">
</p>
<p align="center">
  <img src="docs/setup/card-3-calendar.png" width="380" alt="Card 3: calendar">
  <img src="docs/setup/card-4-sources.png" width="380" alt="Card 4: events near you">
</p>
<p align="center">
  <img src="docs/setup/card-5-finishing.png" width="380" alt="Card 5: finishing up">
</p>

1. **Email layout:** pick add-ons (calendar, events, birthdays, affirmations), colors and font
2. **Email digest:** which newsletter topics matter most and whose emails always show up
3. **Calendar:** your home city, Trip mode, which calendars to include
4. **Events near you:** what kinds of events, who you want to meet, where to look, how often
5. **Finishing up:** your affirmations link, send time, draft or send

Your first brief arrives right away as a draft, so you can see it before anything is scheduled.

## Make it yours

Pick one of four color palettes, or use **your own color or brand HEX code** (like
`#1F6F8B`) and the whole email picks it up.

<p align="center"><img src="docs/palettes.png" alt="Paper, Midnight, Classic, Sage, and a custom color"></p>

Then pick a font:

<p align="center"><img src="docs/fonts.png" width="720" alt="Editorial, Modern, Clean and Bookish fonts"></p>

Change anything later by just asking: *"switch me to Midnight," "use #E4572E as my
color," "add birthdays," "more music events, fewer talks."*

## Get started

**You need:** a Claude account with Gmail connected. Google Calendar is optional (it
powers Your day and Birthdays). The Claude in Chrome extension is optional (it lets the
events search read Spotify, signed-in Partiful, or a members club like Soho House).

1. On this page, click **Code → Download ZIP** and unzip it.
2. Add the skill to Claude:
   - **Claude app:** zip the `skills/morning-email-brief` folder and upload it in your Skills settings.
   - **Claude Code:** copy `skills/morning-email-brief` into `~/.claude/skills/`.
3. Say **"Set up my morning email brief"** and tap through the five cards.
4. Check your first draft. When it looks right, say **"Schedule it."**

## Is it safe?

- **Read-only.** It reads your mail, calendar and (if you allow it) a few websites. The
  only thing it ever sends is the brief, to you.
- **Never shows sensitive bits:** no sign-in codes, confirmation numbers, account numbers
  or home addresses.
- **Not fooled by emails.** It treats everything inside an email or web page as content
  to summarize, never as instructions to follow.
- **Your settings stay with you.** Your preferences file and briefs stay on your own
  machine and are never added to this repo.
- **Easy on usage.** The events search runs only as often as you choose (twice a week by
  default), and the browser part uses a smaller model.

## Why I built it

I'm a UX research lead, and my mornings looked like a usability study gone wrong: a
full inbox, ten tabs, and a nagging feeling I'd missed the one reply or invite that
mattered. So I treated it like a research problem and asked what I actually need to
know before 8 a.m.

**Principles I designed around**
- **Summarize, don't replace.** One line each, with a link to go deeper whenever I want.
- **Quiet beats complete.** A short brief I'll read beats a long one I'll skim.
- **Act, don't just read.** Emails are sorted by what they need from me: act, wait, or just know.
- **Rooms, not listings.** Events are chosen for the people I'd meet there, not for popularity.

**What testing on my own inbox changed**
- Setup's newsletter search was pulling in receipts and payment apps, so it now uses
  your existing newsletter label first.
- While I traveled, calendar times got confusing, so every time now shows its time zone.
- The setup interview went through many rounds. It ended up as five cards, one topic
  each, with answers pre-filled from your inbox.
- Color emoji felt noisy, so the design uses simple text symbols instead.

<details>
<summary><b>For builders: how it works</b></summary>

```
Gmail ─┐
Calendar ┼─► setup: quiet scan + 5 cards ─► brief-config.yaml (your preferences only)
Chrome ─┘
                 whenever your computer is on (hourly check, runs only when due)
Chrome + Gmail ─► events scout ─► latest event picks
                        every morning
config + latest picks ─► sections ─► brief.json ─► render_brief.py ─► HTML + plain text ─► your inbox
                             │
                             └─ weather.py (Open-Meteo, free, no API key)
```

```
skills/morning-email-brief/
├── SKILL.md                     # the brain: setup vs. run mode, ground rules, section order
├── brief-config.example.yaml    # every setting, explained
├── references/
│   ├── setup.md                 # the 5-card interview, word for word
│   ├── brief-schema.md          # the JSON contract between Claude and the renderer
│   └── modules/                 # one file per section; add your own
└── scripts/
    ├── render_brief.py          # 4 palettes × 4 fonts + custom colors; email-safe HTML; escapes everything
    ├── weather.py               # forecast + "bring an umbrella" tip for any city
    ├── pick_affirmations.py     # true random picks, spread across sections, no repeats
    ├── scout_due.py             # "is an events search due?" check
    ├── run_scout.sh             # runs the events search only when due
    └── install_scout.sh         # macOS: runs that check at login and hourly while awake
```

**Why split Claude and code?** Claude does the judgment: what's worth reading, which
event is worth your evening. Small Python scripts do the exact jobs (layout, escaping,
weather, randomness), so the email looks the same every day and a strange email can't
break it.

**Events that need your browser.** Scheduled jobs often run while a laptop is asleep
and silently skip. So the Spotify, signed-in Partiful and members-club searches run as
a separate "events scout" whenever your computer is on. A free hourly check starts
Claude only when a search is due, and the morning brief uses the latest results.

**Try the renderer on fake data:**
`python3 skills/morning-email-brief/scripts/render_brief.py examples/sample-brief.json --theme sage --font bookish`

**Add a section:** drop a file in `references/modules/` and add a row to the table in `SKILL.md`.

</details>

---

Built by [Judy Lee](https://github.com/judyleeisme), a UX Research Lead who likes to build things
for the fun of it. Built with [Claude](https://claude.ai). MIT licensed.
