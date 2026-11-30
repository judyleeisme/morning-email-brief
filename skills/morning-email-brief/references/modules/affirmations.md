# ♡ Affirmations (optional)

Source: `affirmations.source`, the link the user pasted at setup. It can be:
- a **Notion** page URL → read with the Notion connector
- a **Google Doc** URL → read with the Google Docs/Drive connector
- a **local path** (`.md` / `.txt`) → read the file

**Build the pool:** every bullet or line that is an affirmation. Skip headings, intro
quotes, and any section named in `affirmations.exclude_sections`. Re-read the source
every run so edits show up.

**Pick 3 at random with code, not by hand:**

```bash
python3 scripts/pick_affirmations.py pool.txt --n 3 --exclude last_brief.txt
```

The script spreads picks across sections when it can, and avoids lines used in the
previous brief.

**Quote exactly** as written: their capitals, punctuation, and wording. Never trim,
soften or rewrite.

If the source can't be read or the pool is empty, omit the section silently and
mention it in your final reply.
