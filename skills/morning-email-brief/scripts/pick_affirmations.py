#!/usr/bin/env python3
"""Pick N affirmations at random, spread across sections, skipping recent ones.

Pool file format: one affirmation per line. A line starting with '#' starts a new
section (e.g. '# Work & creative path'). Blank lines are ignored.

Usage:
    python3 pick_affirmations.py pool.txt --n 3 [--exclude last_brief.txt] [--seed 42]
"""
import argparse
import random
import re
import sys


def clean(line):
    """Drop a leading bullet or list number: '1. I am calm' -> 'I am calm'."""
    return re.sub(r"^(?:[-*•☆♡✿]\s*|\d+[.)]\s+)+", "", line.strip()).strip()


def load_pool(path):
    sections, current = {}, "_"
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.strip()
            if not line:
                continue
            if line.startswith("#"):
                current = line.lstrip("#").strip() or "_"
                continue
            text = clean(line)
            if text and text not in sections.setdefault(current, []):
                sections[current].append(text)
    return sections


def pick(sections, n, exclude, rng):
    everything = [x for v in sections.values() for x in v]
    pools = {k: [x for x in v if x not in exclude] for k, v in sections.items()}
    pools = {k: v for k, v in pools.items() if v}
    chosen = []
    # One from each of n different sections when possible...
    for sec in rng.sample(list(pools), min(n, len(pools))):
        chosen.append(rng.choice(pools[sec]))
    # ...then top up from everything left.
    rest = [x for v in pools.values() for x in v if x not in chosen]
    chosen += rng.sample(rest, min(n - len(chosen), len(rest)))
    # Short list? Reuse a recent line rather than come up short.
    rest = list(dict.fromkeys(x for x in everything if x not in chosen))
    chosen += rng.sample(rest, min(n - len(chosen), len(rest)))
    return chosen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pool")
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--exclude", help="file of lines used last time")
    ap.add_argument("--seed", type=int)
    a = ap.parse_args()
    exclude = set()
    if a.exclude:
        try:
            with open(a.exclude, encoding="utf-8") as fh:
                exclude = {clean(line) for line in fh if line.strip()}
        except OSError:
            pass  # no previous brief yet: nothing to avoid
    try:
        sections = load_pool(a.pool)
    except OSError as err:
        raise SystemExit(f"couldn't read the affirmations list ({err}); leave affirmations out")
    for line in pick(sections, a.n, exclude, random.Random(a.seed)):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
