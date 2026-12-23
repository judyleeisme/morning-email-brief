# Morning Email Brief ☼

**A Claude Skill that turns your inbox and calendar into one daily summary email.**

For people who love an organized life but feel a little overwhelmed by everything begging
for their attention. Each morning you get one email with:

1. **Today's meetings and your week ahead**, with the weather wherever you'll be
2. **What might need your action**, pulled from the rest of your inbox
3. **Newsletters actually worth reading**, each with a one-line summary
4. **Events, concerts, and conferences** picked for your taste, in your area

Every line links back to the original, so you can always click in for the full story.

Works with **Gmail** and **Google Calendar**, inside your own Claude account. It's free, and setup takes about five minutes.

**[Download the skill](https://github.com/judyleeisme/morning-email-brief/raw/main/morning-email-brief.zip)** · [How to install it](#get-started) · [Is it safe?](#is-it-safe)

<p align="center"><img src="images/example-computer-phone.png" width="860" alt="A full example of the Morning Brief email, shown on a computer in two columns and on a phone in one column"></p>
<p align="center"><sub>A full example with made-up data (Paper colors, Clean font). Click the image to zoom in.</sub></p>

The same email fits both screens: two columns on your computer, and one smaller column on your phone.

## Make it yours

**Pick a color scheme.** There are four, or you can use your own color or brand HEX code.

<p align="center"><img src="images/color-schemes.png" width="860" alt="The same email in four color schemes: Paper, Midnight, Classic, and Sage"></p>

**Pick a font.**

<p align="center"><img src="images/font-samples.png" width="680" alt="Four fonts: Editorial, Modern, Clean, and Bookish, each showing Good morning, Judy"></p>

**Pick your sections.** Only the email digest (action items and newsletters) is always on.
Calendar, events, birthdays, and affirmations are add-ons.

You can change anything later by just asking: *"switch me to Midnight," "use #E4572E as my
color," "add birthdays," "more music events, fewer talks," "make it one column."*

## What's in your morning email

Every morning, Claude checks the places your life already lives, then writes one email.

<p align="center"><img src="images/how-it-works.gif" width="820" alt="Animation: on a laptop, mock screens of Google Calendar, Gmail, Contacts, Spotify, Partiful, and a members club open one at a time, while the morning email fills in section by section"></p>
<p align="center"><sub>Mock screens and made-up data. Spotify, Partiful, and members clubs are optional.</sub></p>

In the order you'll read it:

| Section | What you get | Comes from | Click in |
|---|---|---|---|
| **Greeting, date, and weather** | "Good morning" with your name, today's date, and a weather box with the high, the low, and a tip like "Bring an umbrella" | Your home city, or wherever you're traveling ([weather is optional](#weather-turn-it-on-or-skip-it)) | |
| **Today's affirmations** | Three lines picked at random from your own list | Your own list (a Notion page, Google Doc, or file) | "all affirmations →" |
| **✿ Today's meetings** | Today's events with their time zones, plus the weather wherever you'll be | Google Calendar | |
| **❀ Week ahead** | The next few days at a glance: your busiest day, deadlines (including ones buried in your newsletters), open evenings, and birthdays (marked ✧) | Google Calendar, Contacts, and Gmail | "open →" on deadlines |
| **⌕ Possible action items** | Emails that need you (ACT), replies you're waiting on (WAITING), and good-to-knows (FYI). Items that stay open carry a "day 3" count; anything already on your calendar is left out | Gmail | "open →" jumps to the email |
| **✎ Newsletters** | A one-line summary of each newsletter, its read time, and a pick of the morning | Gmail | "read →" opens the full post |
| **☆ Events you might be interested in** | Industry dinners, conferences, concerts, talks, and run clubs picked for your taste, each with a "Who's there" line and a ✓ when it fits a free evening | Your invites, Luma, Partiful, Spotify, and a members club like Soho House | RSVP, Book, or Tickets buttons |

Add or remove any of these sections whenever you like.

Your inbox stays exactly as it was. The brief only reads and summarizes; it never
archives, deletes, replies, or marks anything as read.

## Easy setup, personalized to you

Say "Set up my morning email brief" and Claude asks you five tappable cards about what you
want to see. It scans your inbox first, so most answers are already filled in for you.

<p align="center">
  <img src="images/cards/card-1-name.png" width="400" alt="Card 1: what should I call you">
  <img src="images/cards/card-1-addons.png" width="400" alt="Card 1: pick your add-ons">
</p>

<details>
<summary><b>See more of the cards</b></summary>
<br>
<p align="center">
  <img src="images/cards/card-2-digest.png" width="400" alt="Card 2: email digest">
  <img src="images/cards/card-3-calendar.png" width="400" alt="Card 3: calendar">
</p>
<p align="center">
  <img src="images/cards/card-4-events.png" width="400" alt="Card 4: what kinds of events">
  <img src="images/cards/card-4-people.png" width="400" alt="Card 4: who do you want to meet">
</p>
<p align="center">
  <img src="images/cards/card-5-time.png" width="400" alt="Card 5: finishing up">
</p>
</details>

The five cards:

1. **You & your email:** what to call you, plus your sections, colors, and font
2. **Email digest:** which newsletter topics matter most and whose emails always show up
3. **Calendar & location:** your home city, Trip mode, which calendars to include
4. **Events near you:** what kinds of events, who you want to meet, where to look, how often
5. **Finishing up:** your affirmations link, send time, and draft or send

Your first brief arrives right away as a draft, so you can see it before anything is scheduled.

## Get started

**You need:** a Claude account with Gmail connected. Right now it works with Gmail and
Google Calendar only (not Outlook or Apple Mail). Calendar is optional, and so is the
Claude in Chrome extension, which lets the events search read Spotify, signed-in
Partiful, or a members club like Soho House. Those browser searches also need
[Claude Code](https://code.claude.com/docs/en/quickstart) on your computer. Everything else works without it.

1. **[Download morning-email-brief.zip](https://github.com/judyleeisme/morning-email-brief/raw/main/morning-email-brief.zip)**. No need to unzip it.
2. In the Claude app, open **Customize > Skills**, click **+**, then **Create skill > Upload a skill**, and pick the zip. (No **Customize**? Look under **Plugins**.) If uploading is off, first turn on **Create and edit files** in Settings > Capabilities.
3. Say **"Set up my morning email brief"** and tap through the five cards.
4. Choose [weather on or off](#weather-turn-it-on-or-skip-it). It's one setting, with no API key.
5. Check your first draft. When it looks right, say **"Schedule it."**

<sub>Using Claude Code instead? Unzip it into `~/.claude/skills/`.</sub>

## Weather: turn it on, or skip it

The brief can show today's weather at the top of your email. It's **free, with no API key and no
account to create**. But Claude's cloud blocks outside websites until you say yes, so pick one:

### Option A: Turn weather on (about a minute, once)

1. In a web browser, open **[Claude Settings > Capabilities](https://claude.ai/settings/capabilities)**.
2. Make sure **Use the internet while making files** is on.
3. Next to **Allowed websites**, click **Manage**. If it's set to None, choose **Standard download sites only**.
4. Under **Add a website**, type `api.met.no` and add it. That's the Norwegian Meteorological Institute, which covers the whole world.
5. Start a new chat and say **"test my morning brief weather."** You should see today's forecast for your city.

You need a paid Claude plan to add a website. On a Team or Enterprise plan, ask your admin.

### Option B: No weather

Say **"turn off weather in my morning brief."** There's nothing to connect, and the rest of your email stays the same.
Changed your mind? Say "turn weather back on."

If you do neither, the brief still works. It just leaves weather out instead of guessing.

<sub>**Running it in Claude Code on your own computer?** Weather works right away, with nothing to turn on. For a Claude Code cloud task, add `api.met.no` under Edit > Cloud environment > settings icon > Network access: Limited > Allowed domains.</sub>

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
<summary><b>Why is my weather missing?</b></summary>

Most likely the weather website isn't allowed yet. Follow [Option A](#weather-turn-it-on-or-skip-it) above, then say "test my morning brief weather." If you'd rather not have weather at all, say "turn off weather in my morning brief."

</details>

<details>
<summary><b>Does it work on my phone?</b></summary>

Yes. The email is two columns on a computer and switches to one column with smaller text on a phone. Say "make it one column" if you'd like a single column everywhere.

</details>

<details>
<summary><b>Can I change how it looks later?</b></summary>

Any time. Say "switch me to Sage," "use the Bookish font," or "remove affirmations," and the next email follows.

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
4. **Your settings stay with you.** Your preferences stay in your own Claude account or on your
   own computer, and are never added to this repo. If weather is on, the weather service
   sees only the rough location of the city, never your name or email.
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
                             └─ weather.py (MET Norway + Open-Meteo, free, no API key)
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
    ├── render_brief.py          # 4 color schemes × 4 fonts + custom colors; two columns that stack on phones; escapes everything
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
- One long column meant a lot of scrolling on a laptop, so the email is now two columns
  on a computer and one smaller column on a phone.
- Birthdays were easy to miss in their own section, so they now sit inside the week
  ahead, on the day they happen.
- Deadlines hid inside newsletter summaries, so dated ones now also land on their day in
  the week ahead, with a link.
- "Your meeting moved" emails were cluttering action items even though the calendar already
  showed them, so the brief now leaves out anything the calendar covers.
- Action items either repeated every day or vanished without being done, so open items now
  carry a day count, and after five days they move to one "Still open" line.
- Event picks ignored how full the week was, so picks on a free evening are now marked ✓.

</details>

---

Built by [Judy Lee](https://github.com/judyleeisme), a UX Research Lead who likes to build things
for the fun of it. Built with [Claude](https://claude.ai). MIT licensed.

Weather data from [MET Norway](https://api.met.no/) and [Open-Meteo](https://open-meteo.com/), both licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
