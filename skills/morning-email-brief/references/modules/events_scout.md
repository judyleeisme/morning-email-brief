# ☆ Events scout: runs whenever your computer is on

The browser sources (Spotify, signed-in Partiful, members-club pages) need the user's
own computer with Chrome open. Scheduled jobs often fire while a laptop is asleep and
then silently skip. So the scout **isn't tied to a clock time**: it runs whenever the
computer is on and the last scout is getting stale, and the brief uses whatever the
most recent scout found.

```
log in / every hour while the computer is awake
        │
scripts/run_scout.sh ──► scout_due.py: is the last scout older than events.scout_every_hours?
        │ no → exit quietly            │ yes
        ▼                              ▼
     (nothing)          claude --chrome -p "Run the events scout from my morning-email-brief skill"
                                       │
                         scout writes results ─► events-scout.json (local)
                                             └─► Gmail draft "[morning-email-brief] events scout YYYY-MM-DD"
                                                 (so a brief running in the cloud can read it too)
```

## Credits: what costs what
- The hourly check (`run_scout.sh` → `scout_due.py`) is a plain script. **It uses no
  Claude credits**; Claude only starts when a scout is actually due.
- Only the browser sources need the computer: Spotify, signed-in Partiful, signed-in
  club pages. Email and public listings (Luma, public Partiful, Eventbrite) run inside
  the brief from anywhere, no computer needed.
- Browser reading is the expensive part. To keep it lean:
  - **Follows the frequency they chose** in setup: twice a week (84h, default), weekly (168h), or every other week (336h).
  - **Spotify artists are cached** for `events.sources.spotify.refresh_days` (default 30):
    playlists are read once a month into `artists-cache.json`; weekly scouts only look up
    those artists' shows on ticket sites.
  - **Clubs default to email mode** (their "what's on" emails), which is cheap; account
    mode (reading the signed-in page) is opt-in.
  - The scout runs on a **smaller model** (`SCOUT_MODEL`, default `sonnet`).
  - Hard caps: ~15 page reads per scout, ~40 ticket-site lookups max.
- **Lean mode** (`events.mode: lean`): no browser sources and no scout at all; the brief
  covers email + public listings on its own. Cheapest; recommended unless Spotify or a
  signed-in club really matters to them.

## When the scout runs (this file)
1. Read `brief-config.yaml`. Window: today through ~8 weeks (skip dates they're away).
2. Gather candidates from the **browser** sources in `events.sources` (the brief covers
   email and public listings itself), following `events.md` (same quality bar, room lines,
   read-only browser rules, verification). Up to ~15 candidates.
   - Spotify: if `artists-cache.json` is younger than `spotify.refresh_days`, use it and
     skip reading playlists. Otherwise read the ~15 most recent playlists once, save the
     artist list (with how many playlists each appears in) to `artists-cache.json`, then
     look up shows.
3. Write `events-scout.json` next to `SKILL.md`:
   `{"scouted_at": "<ISO time>", "city": "…", "items": [...same shape as events.items...],
     "ongoing": [...], "signed_out": ["Spotify"], "screened": 31, "source_counts": {...}}`
4. Also save it as a Gmail **draft** (no recipients) with subject
   `[morning-email-brief] events scout <YYYY-MM-DD>` and the JSON as the plain-text body.
   If an older scout draft exists and your Gmail tools can edit drafts, update that one;
   otherwise add a new one. The brief always reads the newest. Never delete a draft.
5. Run `python3 scripts/scout_due.py --mark-done` if steps 3–4 worked, **even if a site was signed
   out**: list that site in `signed_out` and move on, so one login wall doesn't restart Claude
   all day.

If Chrome itself can't be reached, note "browser unavailable" and **don't** mark done. The
trigger waits about 6 hours between unfinished attempts, so it won't burn through usage.

## How the brief uses it (on `events.days`)
1. Load the newest scout result (local file, else the newest scout draft) from the last 15 days.
2. Drop past events, anything already shown in a previous brief, and anything that
   clashes with a later calendar change.
3. Top up with a quick email-only check for invites that arrived since the scout.
4. Choose the final picks per `events.md`. If a site needs signing back in, set `notice`.
5. No scout result in 15 days → run the email + public web sources yourself, and mention
   it in your final reply (not in the email).

## Install the trigger (one time, during setup)
**Needs:** Claude Code for the terminal, signed in (the desktop app alone has no `claude`
command), the Claude in Chrome extension, and a copy of `brief-config.yaml` next to `SKILL.md`
**on that computer**. If they set up in the Claude app, give them that file and tell them where it goes.
If they don't have or want Claude Code, leave the Chrome sources off and say why in one line.
For concerts, offer to type a few favorite artists instead
(`events.sources.ticketing.favorite_artists`), which works from anywhere.

- **macOS:** `bash scripts/install_scout.sh`. Creates a LaunchAgent that runs at login and
  hourly while the Mac is awake, so a scout happens within about an hour of opening the lid. It does nothing unless a scout is due, so it's cheap.
  Undo: `bash scripts/install_scout.sh --uninstall`.
- **Windows / Linux:** run `scripts/run_scout.sh` from Task Scheduler ("At log on" +
  repeat hourly) or cron (`@reboot` plus `0 * * * *`).

**What it may do on its own.** Nobody is there to click "allow", so `run_scout.sh` allows a
short list up front: open and read pages in Chrome, search the web, save its own two result files,
record that it ran, and search for or write Gmail drafts. It can't click, type, or fill in forms on a
site, or send mail. Anything else is refused.

**Do the first run together:** open `claude --chrome` in a terminal, say "run the events scout",
and check that `events-scout.json` was saved. If a later run can't save, `.scout.log` says so.
