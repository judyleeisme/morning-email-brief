# Setup: build the user's profile

Goal: a `brief-config.yaml` (see `../brief-config.example.yaml`) that reflects **this**
user, in about 5 minutes and **5 tap-through cards** (each card is one topic). Infer quietly from their accounts
first, so most answers are pre-filled and they mostly confirm.

## How to ask: pop-up cards, not a wall of text
Ask every question below with your **multiple-choice question tool** (in Claude Code
and the Claude app this shows as a pop-up card with tappable options and an "Other" box
for typing). Rules:
- One card at a time, **at most 4 questions per card**, 2–4 options per question.
- Put the recommended option first and mark it "(Recommended)".
- Pre-fill options from the quiet scan (their real newsletters, city, platforms).
- Use multi-select where more than one answer makes sense.
- Free text (a link, a name) goes in the card's type-your-own box (apps label it
  "Other" or "Something else"). Never name that box in the copy; say "type your own".
- If the scan found only one option for a question, add "Something else: Type your own" as the second.
- Skip any card or question that doesn't apply to what they picked.
- If no question tool exists, ask the same cards as short numbered lists in chat.

Before Card 1, send one short line: "I'll set up your Morning Email Brief in up to 5 quick cards. Most answers are pre-filled; mostly you'll just confirm."

## Step 0: Check access (silent)
Confirm you can search Gmail. If not, explain which connector they need (a Gmail
connector in the Claude app, or a Gmail MCP server in Claude Code) and stop.
Note what else is available: Google Calendar, web search, a docs connector (Notion /
Google Docs), and Claude in Chrome. Only offer options they can actually use.

## Step 1: Quiet scan (silent, ~10 searches, metadata and snippets only)
- **First name:** from the connected Gmail account's display name (or how they sign their
  sent mail). This pre-fills the first question of Card 1.
- **Newsletters:** first look for an existing label named like "Newsletters" / "Reading" /
  "Subscriptions"; if there is one, use it. Otherwise search
  `newer_than:30d (from:substack.com OR from:beehiiv.com OR from:convertkit.com OR from:ghost.io OR "view this post on the web" OR "read online") -category:promotions -category:purchases`.
  (A bare `unsubscribe` search pulls in receipts and store promos.) Keep the top ~15 senders.
- **Interests:** 3–6 topic tags from newsletter names and subjects.
- **Home city:** from local newsletters, event confirmations, calendar locations.
- **Event habits:** `newer_than:90d (partiful OR lu.ma OR luma OR eventbrite OR "you're registered" OR RSVP OR tickets)`.
- **Clubs and memberships:** senders like members clubs, museums, venues, studios.
- **Music:** ticketing mail → candidate artists.
- **Calendar:** which calendars exist; recurring blocks they might want hidden.
- **Trips:** upcoming flight or hotel confirmations.

## The 5 cards
Use this copy as written: short, plain, direct. The first question on each card starts
with "Card N of 5 · {Topic}." so people always know where they are and what the card is for.
Each card covers one topic. Ask follow-ups only when needed (see after Card 5).

Every question already has a box for typing a different answer, so the options don't
need to mention it. When typing is the expected answer, the copy says "type your own".

**Which cards to show.** Cards 1, 2, and 5 always. Card 3 if they picked Calendar, Events,
or Birthdays. Card 4 only if they picked Events. Keep the numbers as written (don't
renumber); when you skip a card, say so in one line before the next one, e.g. "Skipping
Card 4 (events), since you didn't add it."

**Card 1 of 5 · You & your email**
1. "Card 1 of 5 · You & your email. What should I call you? (Your brief opens with
   \"Good morning, ___\")" · {first name from Gmail} (Recommended): "From your Gmail account" ·
   A nickname: "Type your own". Save the answer as `profile.first_name`. If the scan found
   no name, offer instead: My name: "Type your own" · No name: "Just say \"Good morning\"".
2. "Every brief includes an email digest: newsletters + messages to act on.
   Pick any add-ons:" (multi) · Calendar (Recommended): "Today's meetings, weather,
   and your week ahead" · Events near you: "Things to do, picked for your taste" ·
   Birthdays: "Shown in your week ahead" · Affirmations: "3 a day from your own list"
3. "Pick a color scheme. (Or type any color, like \"navy\" or #E4572E.)" ·
   Paper (Recommended): "Cream and burgundy" · Midnight: "Black and pink" ·
   Classic: "White and blue" · Sage: "Off-white and green"
   A typed color becomes `look.accent` (as a #RRGGBB hex code; convert color names yourself)
   on the Paper scheme.
4. "Pick a font." · Editorial (Recommended): "Magazine serif (Didot)" · Modern: "Rounded sans (Futura)" ·
   Clean: "Simple sans (Helvetica)" · Bookish: "Classic serif (Baskerville)"

**Card 2 of 5 · Email digest** (pre-filled from the scan)
1. "Card 2 of 5 · Email digest. Which topics should I put first? (Found in your
   newsletters. Or type your own.)" (multi) · up to 4 inferred topics, each with
   "e.g. {a newsletter they get}". Save to both `profile.interests` and `newsletters.pick_topics`.
2. "Read newsletters from your Gmail label \"{label}\"?" · Yes (Recommended): "Use my label" ·
   No: "Find them for me" (skip this question if no such label exists)
3. "Whose emails should always show up? (Or type names.)" (multi) · up to 3 real people
   who emailed recently ("Emailed this week") · No one specific: "I'll use my judgment"

**Card 3 of 5 · Calendar & location** (ask each question only if it applies)
1. (if Calendar or Events) "Card 3 of 5 · Calendar & location. What's your home city?
   (Used for weather and events. Or type your own.)" · inferred city (Recommended):
   "Found in your calendar and event emails" · runner-up city: "Also found in your email".
   Set `profile.timezone` from this city, even if their calendar uses another zone
2. (if Calendar or Events) "Trip mode: when you travel, switch weather and events to where
   you are?" · On (Recommended): "I'll spot trips in your email and calendar" ·
   Off: "Always use my home city"
3. (if Calendar) "Which calendars should I include?" (multi) · All of them (Recommended):
   "Every calendar you own" · then up to 3 of their calendars by name
4. (if Birthdays) "Birthdays: how far ahead should I look?" · Next 3 days (Recommended):
   "Time to send a note" · Today only: "Just the day itself" · Next 7 days: "A full week of notice"

**Card 4 of 5 · Events near you** (only if Events was picked)
1. "Card 4 of 5 · Events near you. What kinds of events? (Or type your own.)" (multi) ·
   Networking: "Industry dinners, salons, meetups" · Live music: "Concerts and shows" ·
   Arts & culture: "Museums, talks, film, readings" · Wellness: "Run clubs, yoga, sound baths"
2. "Who do you want to meet? (Or type your own.)" (multi) · Founders & builders:
   "Startups, AI, tech" · Designers & researchers: "UX, product, design" ·
   Artists & musicians: "Creative community" · Anyone interesting: "No preference"
3. "Where should I look?" (multi) · Email + Luma + Partiful (Recommended): "Your invites and
   public listings. Lightest on usage." · Spotify: "Concerts from artists you listen to. Needs Chrome." ·
   Partiful (signed in): "What friends are going to. Needs Chrome." ·
   A members club: "Like Soho House (signed in). Needs Chrome."
4. "How often should I search for new events?" · Twice a week (Recommended):
   "New picks Mon + Thu" · Once a week: "New picks Mondays. Lighter on usage." ·
   Every other week: "New picks every other Monday. Lightest on usage". Save as `events.search_every` and set
   `events.scout_every_hours` to 84 / 168 / 336 and `events.days` to Mon+Thu / Mon / Mon (every other week).

"Needs Chrome" means the Claude in Chrome browser extension. If they pick any "Needs
Chrome" source, say in one line after the card: "These need Claude Code
and the Claude in Chrome extension on your computer; I'll walk you through it at the end." If they don't have
either one, follow "Needs" in `modules/events_scout.md`: say so and leave those sources off. Offer the events scout install at the end.

**Card 5 of 5 · Finishing up**
1. (if Affirmations) "Card 5 of 5 · Finishing up. Where are your affirmations?" ·
   I have a list: "Paste a link to a Notion page, Google Doc, or file" · Start me a list:
   "I'll write 12 lines you can edit" (see `modules/affirmations.md`)
2. "What time should your brief arrive? (Your local time. Or type your own.)" ·
   6am (Recommended): "Ready before you wake up" · 7am: "With your coffee" · 8am: "At the start of work"
3. "Send it, or save it as a draft first?" · Save as a draft (Recommended): "It waits in
   your Gmail Drafts at that time. Say \"start sending it\" whenever you're ready." · Send to my inbox: "Starts once you schedule it"
4. "Which email should it go to?" · {connected address} (Recommended): "Your connected Gmail" ·
   Another address: "Type your own"
(If Affirmations is off, question 2 carries the "Card 5 of 5 · Finishing up." opener.)

**Follow-ups.** If someone picks an option that needs typing (I have a list, Another address,
A nickname, a members club) but leaves the box empty, ask for just that one thing as a one-question
card, pre-filled from the scan when possible, e.g. "Which members club?" · {club found in
their email}: "Found in your email" · Another club: "Type your own". Put the one-line
"needs Chrome; runs when your computer is on" note in that question when it applies. After an affirmations
link: read it once, confirm the line count, and ask (small card) whether any section should
be left out of the draw. If you can't read it, say which connector to turn on or suggest a
local `affirmations.md`.

## Step 2: Write the config
Write `brief-config.yaml` (see "Where settings live" in `SKILL.md`), including `profile.first_name` from Card 1.
Picking Calendar turns on `today` and `week_ahead`. Set `weather.units` to `f` in the
United States and `c` elsewhere (from their home city). Leave `look.layout` at `two`.
For anything the cards didn't ask, use the example file's default, except: leave `today.hide`,
`inbox.vip`, `newsletters.known_senders` and `profile.interests` empty unless they told you, and never
copy the example's name, city, address or time zone. Store **preferences only**: no email
contents, and no names beyond the ones they chose. Show a short numbered summary
of their choices (not the YAML), starting with the name you'll greet them by, inside one last card: "Look right?" · Looks right: "Save it
and make my first brief" · Change something: "Type what to change".

## Step 3: First run
Before the first brief, settle weather:

**Weather: on or off.** If they picked Calendar and the brief will run in Claude's cloud, ask one
small card: "Want weather in your brief? It's free, with no API key. You'd allow one website in
your Claude settings, once." · Yes, show me how (Recommended): "About a minute. Needs a paid plan" ·
No weather: "Skip it. Nothing to connect". For yes, show the "Turn weather on" steps in
`modules/weather.md`. For no, save `weather.show: false`. On their own computer, leave it on;
there's nothing to connect.

Run a brief right away in draft mode so they can see it in their theme, then offer to
schedule it, with their settings inside the scheduled task when `SKILL.md` calls for it (and install the events scout if they picked Chrome sources).
