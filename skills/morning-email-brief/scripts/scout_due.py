#!/usr/bin/env python3
"""Decide whether the events scout should run now, and record successful runs.

    scout_due.py                 exit 0 if a scout is due, 1 if not (prints why)
    scout_due.py --mark-done     record that a scout just finished
    scout_due.py --mark-tried    record an attempt (a failed scout waits 6h before trying again)
    scout_due.py --hours 48      override the freshness window

The freshness window is events.scout_every_hours in brief-config.yaml (84h = twice a week by default).
Stdlib only: the config is read with a tiny line parser, not a YAML library.
"""
import argparse
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
STAMP = os.path.join(SKILL, ".last-scout")
TRIED = os.path.join(SKILL, ".last-scout-try")
RETRY_HOURS = 6
CONFIG = os.path.join(SKILL, "brief-config.yaml")


def configured_hours(default=84.0):
    try:
        with open(CONFIG, encoding="utf-8") as fh:
            for line in fh:
                m = re.match(r"\s*scout_every_hours:\s*([\d.]+)", line)
                if m:
                    return float(m.group(1))
    except OSError:
        pass
    return default


def age_hours(path):
    try:
        with open(path) as fh:
            return (time.time() - int(fh.read().strip())) / 3600
    except (OSError, ValueError):
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mark-done", action="store_true")
    ap.add_argument("--mark-tried", action="store_true")
    ap.add_argument("--hours", type=float)
    a = ap.parse_args()
    if a.mark_done or a.mark_tried:
        with open(STAMP if a.mark_done else TRIED, "w") as fh:
            fh.write(str(int(time.time())))
        print("scout recorded" if a.mark_done else "attempt recorded")
        return 0
    if not os.path.exists(CONFIG):
        print("no brief-config.yaml yet; run setup first")
        return 1
    hours = a.hours or configured_hours()
    age_h, tried_h = age_hours(STAMP), age_hours(TRIED)
    if tried_h is not None and tried_h < RETRY_HOURS and (age_h is None or age_h >= hours):
        print(f"tried {tried_h:.0f}h ago without finishing: waiting {RETRY_HOURS}h between attempts")
        return 1
    if age_h is None:
        print("never scouted: due")
        return 0
    if age_h >= hours:
        print(f"last scout {age_h:.0f}h ago (window {hours:.0f}h): due")
        return 0
    print(f"last scout {age_h:.0f}h ago (window {hours:.0f}h): not due")
    return 1


if __name__ == "__main__":
    sys.exit(main())
