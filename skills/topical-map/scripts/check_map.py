#!/usr/bin/env python3
"""Check a topical map for planning errors. Standard library only.

Usage
    python check_map.py topical-map.csv

Columns read. id, parent, fate, type, title, url, main_query, demand,
we_can_add, links_to, anchor, phase. links_to holds ids split by spaces.
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict

NEEDED = ["id", "parent", "fate", "type", "url", "main_query", "demand", "we_can_add", "links_to", "anchor", "phase"]
FATES = {"keep", "improve", "merge", "section", "new", "retire"}
PAGE = {"keep", "improve", "new"}  # fates that leave a page of their own


def main():
    ap = argparse.ArgumentParser(description="Check a topical map for planning errors.")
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

    faults = []
    by_id = {r["id"]: r for r in rows}
    for rid, n in Counter(r["id"] for r in rows).items():
        if n > 1:
            faults.append((rid, "id used %d times" % n))
    queries, anchors = defaultdict(list), defaultdict(set)
    for r in rows:
        rid, fate, kind = r["id"], r["fate"].lower(), r["type"].lower()
        if fate not in FATES:
            faults.append((rid, "fate is %r" % r["fate"]))
        if not r["demand"]:
            faults.append((rid, "demand is empty. Use a number, signal: ... or not counted"))
        parent = r["parent"]
        if not parent:
            faults.append((rid, "no parent"))
        elif parent.lower() != "home" and parent not in by_id:
            faults.append((rid, "parent %s is not on the map" % parent))
        else:
            seen, cur = {rid}, parent
            while cur in by_id:
                if cur in seen:
                    faults.append((rid, "parents form a loop"))
                    break
                seen.add(cur)
                cur = by_id[cur]["parent"]
        links = r["links_to"].split()
        for target in links:
            if target not in by_id:
                faults.append((rid, "links to %s which is not on the map" % target))
            elif by_id[target]["fate"].lower() not in PAGE:
                faults.append((rid, "links to %s which will not be a page of its own" % target))
        if fate in PAGE:
            queries[" ".join(r["main_query"].lower().split())].append(rid)
            if not r["url"]:
                faults.append((rid, "no URL, existing or planned"))
            if r["anchor"]:
                anchors[r["anchor"].lower()].add(rid)
            if kind == "supporting" and parent in by_id and parent not in links:
                faults.append((rid, "does not link up to its parent %s" % parent))
            if kind == "pillar" and fate == "new" and not r["we_can_add"]:
                faults.append((rid, "new pillar with nothing we can add"))
            if kind == "supporting" and fate == "new" and parent in by_id:
                try:
                    if int(r["phase"]) < int(by_id[parent]["phase"]):
                        faults.append((rid, "planned before its pillar %s" % parent))
                except ValueError:
                    faults.append((rid, "phase is not a number"))
    for q, ids in queries.items():
        if q and len(ids) > 1:
            faults.append((", ".join(ids), "share the main query %r" % q))
    for a, ids in anchors.items():
        if len(ids) > 1:
            faults.append((", ".join(sorted(ids)), "share the anchor %r" % a))
    kids = Counter(r["parent"] for r in rows if r["fate"].lower() in PAGE)
    for r in rows:
        if r["type"].lower() == "pillar" and r["fate"].lower() in PAGE and kids[r["id"]] < 2:
            faults.append((r["id"], "pillar with %d supporting pages. Add more or make it a supporting page" % kids[r["id"]]))

    print("# Topical map check")
    print()
    print("Rows %d. Faults %d. Fates %s." % (len(rows), len(faults), ", ".join("%s %d" % kv for kv in Counter(r["fate"].lower() for r in rows).most_common())))
    print()
    if faults:
        print("| Row | Fault |")
        print("|---|---|")
        for f in faults:
            print("| %s | %s |" % f)
        print()
    print("Limits. The script checks structure. It cannot tell whether a page is worth making.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
