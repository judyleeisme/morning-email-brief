# ✎ Newsletters

**Find** newsletters that arrived in the window:
- `label:{newsletters.label} after:{ts}` if a label is configured, plus
- newsletter-style mail without the label (Substack, Beehiiv, "view in browser",
  `List-Unsubscribe` senders) and any `newsletters.known_senders`, plus
- mail under each label in `newsletters.extra_labels` (for people who forward a
  second inbox into this one).

List an issue once even if it arrived twice. Skip `newsletters.skip_senders`.

**Exclude** from the main list: welcome / billing / "subscription ended" notices
(put these in the Also-in line as skips with a link), receipts, promos, security mail,
calendar invites, personal mail.

**Reading mail cheaply:** fetch threads as plain text and read only the first ~3,000
characters of the body; that's enough for a summary and keeps runs fast and cheap. If an
email has no plain-text body (some brand and club emails are HTML only), fetch the full
content and strip the HTML tags before reading.

**For each issue**, read it and write a summary of 1–2 lines (≤28 words) with the
actual takeaway, not "this issue discusses…". Link to the post's web URL if
the email has one ("view in browser", Substack post link), else the thread URL.
Add `minutes`: estimated reading time of the full post (words ÷ 230, rounded up). Leave it out if you only read part of the post and it doesn't
state a reading time.

**Deadlines:** if an issue mentions a dated deadline that fits the reader (a call for
entries, an application, an early-bird price ending) within the next 5 days, also add it
to ❀ Week ahead on its day, linked to the post. Keep the summary as it is.

**Same story, many senders:** if two or more issues lead with the same news or launch,
keep the best one and list the others in its `also_covered` (sender names), so the
reader sees it once.

**★ Pick of the morning:** the single best fit for `profile.interests` and
`newsletters.pick_topics`. Order: pick first, then by fit.

**Overflow:** if there are more than 12, keep the top 10 as items and fold the rest
into `also_in` (sender, subject, link).

**Empty:** `newsletters.items = []`; the renderer shows "Quiet morning; no new newsletters."
