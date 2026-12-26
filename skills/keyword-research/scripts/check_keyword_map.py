#!/usr/bin/env python3
"""Check a finished keyword map against its gate. Standard library only.

Usage
    python check_keyword_map.py keyword-map.csv

Columns read. keyword, group_id, intent, question, stage, page_type, volume,
source. Optional. existing_url, checked, priority.
"""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict

NEEDED = ["keyword", "group_id", "intent", "question", "stage", "page_type", "volume", "source"]
STAGES = ["aware", "learning", "evaluating", "comparing", "checking", "buying", "after purchase"]


def key(text):
    return " ".join(re.sub(r"[^\w\s]", " ", text.lower()).split())


def main():
    ap = argparse.ArgumentParser(description="Check a keyword map against its gate.")
    ap.add_argument("csv_path")
    args = ap.parse_args()
    with open(args.csv_path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        reader.fieldnames = [(f or "").strip().lower() for f in reader.fieldnames or []]
        missing = [c for c in NEEDED if c not in reader.fieldnames]
        if missing:
            sys.exit("Missing columns %s" % ", ".join(missing))
        rows = [{k: (v or "").strip() for k, v in r.items() if k} for r in reader]
    if not rows:
        sys.exit("No rows found.")

    faults, notes = [], []
    groups = defaultdict(list)
    seen = defaultdict(set)
    for r in rows:
        groups[r["group_id"]].append(r)
        seen[key(r["keyword"])].add(r["group_id"])
        for c in ("group_id", "intent", "question", "stage", "page_type", "source"):
            if not r[c]:
                faults.append((r["keyword"], "%s is empty" % c))
        v = r["volume"].lower()
        if not (re.fullmatch(r"[\d,.]+", v) or v.startswith("signal") or v == "not counted"):
            faults.append((r["keyword"], "volume is %r. Use a number, signal: ... or not counted" % r["volume"]))
        if r.get("checked", "").lower() == "assumed":
            notes.append(r["keyword"])
    for kw, ids in seen.items():
        if len(ids) > 1:
            faults.append((kw, "sits in %d groups, %s" % (len(ids), ", ".join(sorted(ids)))))
    answers = defaultdict(set)
    for gid, members in groups.items():
        for c in ("intent", "page_type"):
            vals = {m[c].lower() for m in members if m[c]}
            if len(vals) > 1:
                faults.append((gid, "mixes %s values, %s" % (c, ", ".join(sorted(vals)))))
        for m in members:
            answers[(key(m["question"]), m["intent"].lower())].add(gid)
    for (q, intent), ids in answers.items():
        if q and len(ids) > 1:
            faults.append((", ".join(sorted(ids)), "answer the same question with the same intent, %r" % q))

    print("# Keyword map check")
    print()
    print("Keywords %d. Groups %d. Faults %d. Assumed intent %d." % (len(rows), len(groups), len(faults), len(notes)))
    print()
    if faults:
        print("| Where | Fault |")
        print("|---|---|")
        for f in faults:
            print("| %s | %s |" % f)
        print()
    per_stage = Counter(g[0]["stage"].lower() for g in groups.values())
    print("| Stage | Groups |")
    print("|---|---|")
    for s in STAGES + sorted(set(per_stage) - set(STAGES) - {""}):
        print("| %s | %d |" % (s, per_stage.get(s, 0)))
    print()
    empty = [s for s in STAGES if not per_stage.get(s)]
    if empty:
        print("Empty stages. %s. Fill them or write down why not." % ", ".join(empty))
    print("Limits. The script checks the shape of the map. Whether two questions are the same in other words needs a reader.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
