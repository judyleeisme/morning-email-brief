# Morning Email Brief ☼

**A Claude Skill that turns your inbox and calendar into one daily summary email.**

For people who love an organized life but feel a little overwhelmed by everything begging
for their attention. Each morning you get one email with:

1. **Your schedule for the day**, with the weather wherever you'll be
2. **Newsletters actually worth reading**, each with a one-line summary
3. **What might need your action**, pulled from the rest of your inbox
4. **Events, concerts, and conferences** picked for your taste, in your area

Every line links back to the original, so you can always click in for the full story.

Works with **Gmail** and **Google Calendar**, inside your own Claude account.

<p align="center"><img src="images/example-email-paper.png" width="440" alt="A full example of the Morning Brief email"></p>
<p align="center"><sub>A full example, with made-up data (Paper colors, Clean font).</sub></p>

## Make it yours

Pick one of four color palettes, or use your own color or brand HEX code.

<p align="center"><img src="images/palettes.png" width="760" alt="Paper, Midnight, Classic, and Sage color palettes"></p>

Then pick a font:

<p align="center"><img src="images/fonts.png" width="600" alt="Editorial, Modern, Clean, and Bookish fonts"></p>

You can change anything later by just asking: *"switch me to Midnight," "use #E4572E as my
color," "add birthdays," "more music events, fewer talks."*

## What's in your morning email

Every morning, Claude checks the places your life already lives, then writes one email.

<p align="center"><img src="images/sources-paper.gif" width="820" alt="Animation: on a laptop, mock screens of Google Calendar, Gmail, Contacts, Spotify, Partiful, and a members club open one at a time, while the morning email fills in section by section"></p>
<p align="center"><sub>Mock screens and made-up data. Spotify, Partiful, and members clubs are optional.</sub></p>

In the order you'll read it:

| Section | What you get | Comes from | Click in |
|---|---|---|---|
| **Today's affirmations** | Three lines picked at random from your own list | Your own list (a Notion page, Google Doc, or file) | "all affirmations →" |
| **◷ Your day** | Today's events with their time zones, plus the weather wherever you'll be | Google Calendar | |
| **✦ Week ahead** *(Sundays)* | Busiest day, deadlines, open evenings | Google Calendar | |
| **✎ Newsletters** | One-line summary of each newsletter, its read time, and a pick of the morning | Gmail | "read →" opens the full post |
| **⌕ Possible action items** | Emails that need you (ACT), replies you're waiting on (WAITING), good-to-knows (FYI) | Gmail | "open →" jumps to the email |
| **✧ Birthdays** | Today's and upcoming birthdays | Google Contacts and Calendar | |
| **⚑ Events you might be interested in** | Industry dinners, conferences, concerts, talks, and run clubs picked for your taste, each with a "Who's there" line | Your invites, Luma, Partiful, Spotify, and a members club like Soho House | RSVP, Book, or Tickets buttons |

Add or remove any of these sections whenever you like.

Your inbox stays exactly as it was. The brief only reads and summarizes; it never
archives, deletes, replies, or marks anything as read.

## Easy setup, personalized to you

Say "Set up my morning email brief" and Claude asks you five tappable cards about what you
want to see. It scans your inbox first, so most answers are already filled in for you.

<p align="center">
  <img src="images/setup/card-1-name.png" width="380" alt="Card 1: what should I call you">
  <img src="images/setup/card-1-layout.png" width="380" alt="Card 1: pick your sections">
</p>
<p align="center">
  <img src="images/setup/card-2-digest.png" width="380" alt="Card 2: email digest">
  <img src="images/setup/card-3-calendar.png" width="380" alt="Card 3: calendar">
</p>
<p align="center">
  <img src="images/setup/card-4-events.png" width="380" alt="Card 4: what kinds of events">
  <img src="images/setup/card-4-people.png" width="380" alt="Card 4: who do you want to meet">
</p>
<p align="center">
  <img src="images/setup/card-5-finishing.png" width="380" alt="Card 5: finishing up">
</p>

1. **You & your email:** what to call you, plus your sections, colors, and font
2. **Email digest:** which newsletter topics matter most and whose emails always show up
3. **Calendar:** your home city, Trip mode, which calendars to include
4. **Events near you:** what kinds of events, who you want to meet, where to look, how often
5. **Finishing up:** your affirmations link, send time, and draft or send

Your first brief arrives right away as a draft, so you can see it before anything is scheduled.

## Get started

**You need:** a Claude account with Gmail connected. Right now it works with Gmail and
Google Calendar only (not Outlook or Apple Mail). Calendar is optional, and so is the
Claude in Chrome extension, which lets the events search read Spotify, signed-in
Partiful, or a members club like Soho House.

1. **[Download morning-email-brief.zip](https://github.com/judyleeisme/morning-email-brief/raw/main/morning-email-brief.zip)**. No need to unzip it.
2. In the Claude app, open your Skills settings and upload the zip.
3. Say **"Set up my morning email brief"** and tap through the five cards.
4. Check your first draft. When it looks right, say **"Schedule it."**

<sub>Using Claude Code instead? Unzip it into `~/.claude/skills/`.</sub>

## FAQ

Click a question to expand it.

<details>
<summary><b>Does it cost anything?</b></summary>

The skill is free. It runs inside your own Claude account, so it counts toward your plan's normal usage.

</details>

<details>
<summary><b>How long does setup take?</b></summary>

A few minutes. It's five multiple-choice cards, and most answers are pre-filled from your inbox.

</details>

<details>
<summary><b>How do I pause or stop it?</b></summary>

Say "pause my morning brief" or "stop my morning brief." Your settings are kept, so you can pick it back up any time.

</details>

## Is it safe?

1. **Read-only.** It reads your mail, your calendar, and (if you allow it) a few websites. The
   only thing it ever sends is the brief, to you.
2. **Never shows sensitive bits:** no sign-in codes, confirmation numbers, account numbers
   or home addresses.
3. **Not fooled by emails.** It treats everything inside an email or web page as content
   to summarize, and never follows instructions hidden inside them.
4. **Your settings stay with you.** Your preferences file and briefs stay on your own
   machine and are never added to this repo.
5. **Easy on usage.** The events search runs only as often as you choose (twice a week by
   default), and the browser part uses a smaller model.

## Why I built it

I always have several proverbial pots on the stove. This is how I keep track of what's
important without getting stuck in the weeds of everything vying for my attention. And
if I ever need to chase something down or go deeper, I can always click into it.

**Principles I designed around**
- **Broad strokes first.** You get one line on each thing, with a link to go deeper if you want.
- **Surfaces potential action items.** Your emails are sorted by what they need from you: act, wait, or just know.
- **Deep personalization to your needs.** Events are chosen for the people you might meet there, or for the culture you love.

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
├── examples/sample-brief.json   # made-up data to try the renderer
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
weather, and randomness), so the email looks the same every day and a strange email can't
break it.

**Events that need your browser.** Scheduled jobs often run while a laptop is asleep
and silently skip. So the Spotify, signed-in Partiful, and members-club searches run as
a separate "events scout" whenever your computer is on. A free hourly check starts
Claude only when a search is due, and the morning brief uses the latest results.

**Try the renderer on fake data:**
`python3 skills/morning-email-brief/scripts/render_brief.py skills/morning-email-brief/examples/sample-brief.json --theme sage --font bookish`

**Add a section:** drop a file in `references/modules/` and add a row to the table in `SKILL.md`.

**What testing on my own inbox changed**
- Setup's newsletter search was pulling in receipts and payment apps, so it now uses
  your existing newsletter label first.
- While I traveled, calendar times got confusing, so every time now shows its time zone.
- The setup interview went through many rounds. It ended up as five cards, one topic
  each, with answers pre-filled from your inbox.
- Color emoji felt noisy, so the design uses simple text symbols instead.

</details>

---

Built by [Judy Lee](https://github.com/judyleeisme), a UX Research Lead who likes to build things
for the fun of it. Built with [Claude](https://claude.ai). MIT licensed.
