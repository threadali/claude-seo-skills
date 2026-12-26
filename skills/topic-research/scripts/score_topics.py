#!/usr/bin/env python3
"""Give each candidate topic a reason to exist now and a score, with the
fast formula for posts and videos. Standard library only.

Usage
    python score_topics.py candidates.csv [--per-topic 3] [--cap 40]

Columns. title, main_topic, topic_share (0 to 1), age_hours, sources, points,
comments, competitor (yes or empty), views, usual_views, usual_items.
Leave a cell empty when the number is not known. It is never read as zero.
"""
import argparse
import csv
import re
import sys
from collections import Counter

PROBLEM = re.compile(r"\?|\b(why|how|error|slow|fix|vs|alternative|fails?|broken|problem|cannot|can't)\b", re.I)
NOISE = re.compile(r"scheduled maintenance|maintenance window", re.I)


def num(row, name):
    try:
        return float((row.get(name) or "").replace(",", ""))
    except ValueError:
        return None


def judge(row):
    title = (row.get("title") or "").strip()
    if NOISE.search(title):
        return None, "maintenance notice"
    share = num(row, "topic_share")
    if not (row.get("main_topic") or "").strip() or share is None or share < 0.5:
        return None, "no main topic"
    age, rival = num(row, "age_hours"), (row.get("competitor") or "").strip().lower() in ("yes", "y", "true", "1")
    points, comments = num(row, "points"), num(row, "comments")
    pull = min(1, ((points or 0) + 2 * (comments or 0)) / 200)
    sources, views, usual = num(row, "sources") or 1, num(row, "views"), num(row, "usual_views")
    items = num(row, "usual_items")
    if rival and views and usual and (items or 0) >= 3 and views > 1.5 * usual:
        reason, strength = "proven", min(1, views / (3 * usual))
        proof = "%s views, %.1fx their usual %s" % (format(int(views), ","), views / usual, format(int(usual), ","))
    elif not rival and age is not None and age <= 48 and (sources >= 2 or pull >= 0.3):
        reason, strength = "hot", max(pull, min(1, sources / 4))
        proof = "%d h old, in %d source%s, discussion %.2f" % (age, sources, "" if sources == 1 else "s", pull)
    elif not rival and PROBLEM.search(title):
        reason, strength = "problem", max(0.3, pull)
        parts = [t for t in ("%d points" % points if points is not None else "", "%d replies" % comments if comments is not None else "") if t]
        proof = "real question" + (", " + ", ".join(parts) if parts else ", discussion not counted")
    else:
        return None, "no reason to post now"
    fresh = max(0, 1 - (72 if age is None else age) / 168)
    score = 0.35 * fresh + 0.30 * strength + 0.35 * min(1, share)
    if age is None:
        proof += ", no date"
    return (round(100 * score), title, row["main_topic"].strip(), reason, proof, "%.2f, %.2f, %.2f" % (fresh, strength, share)), None


def main():
    ap = argparse.ArgumentParser(description="Score topic candidates with the fast formula.")
    ap.add_argument("csv_path")
    ap.add_argument("--per-topic", type=int, default=3)
    ap.add_argument("--cap", type=int, default=40)
    args = ap.parse_args()
    with open(args.csv_path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        reader.fieldnames = [(f or "").strip().lower() for f in reader.fieldnames or []]
        for need in ("title", "main_topic", "topic_share"):
            if need not in reader.fieldnames:
                sys.exit("Missing column %s" % need)
        rows = list(reader)
    kept, dropped = [], []
    for r in rows:
        topic, why = judge(r)
        if topic:
            kept.append(topic)
        else:
            dropped.append(((r.get("title") or "").strip(), why))
    final, used = [], Counter()
    for t in sorted(kept, key=lambda t: (-t[0], t[1])):
        if used[t[2]] >= args.per_topic:
            dropped.append((t[1], "over %d for this main topic" % args.per_topic))
        elif len(final) >= args.cap:
            dropped.append((t[1], "past the list size"))
        else:
            used[t[2]] += 1
            final.append(t)
    clean = lambda s: str(s).replace("|", "/")
    print("# Topic scores")
    print()
    print("Read %d. Kept %d. Dropped %d." % (len(rows), len(final), len(dropped)))
    print()
    print("| Rank | Score | Topic | Main topic | Reason | Proof | Freshness, strength, share |")
    print("|---|---|---|---|---|---|---|")
    for i, t in enumerate(final, 1):
        print("| %d | %s |" % (i, " | ".join(clean(x) for x in t)))
    print()
    print("| Dropped | Why |")
    print("|---|---|")
    for title, why in dropped:
        print("| %s | %s |" % (clean(title), why))
    print()
    print("Limits. Suggestions only. The script cannot tell whether a topic fits the buyer, was covered before or is true. Screen the kept rows by reading them.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
