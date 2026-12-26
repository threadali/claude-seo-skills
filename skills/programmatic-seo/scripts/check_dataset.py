#!/usr/bin/env python3
"""Check whether a dataset can carry a page for each row. Standard library only.

Usage
    python check_dataset.py data.csv --key industry [--need pay_rules,customers]
                            [--min-unique 5]

--key is the column that changes in the page title. --need lists columns a row
must have to earn a page. --min-unique is how many further columns must hold a
value shared by fewer than a tenth of the rows (or by one row in small files).
"""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict

EMPTY = {"", "n/a", "na", "none", "null", "tbd", "-", "unknown", "0"}


def norm(text, key):
    """Lower case, with the row's own key taken out, so swapped names do not count."""
    text = " ".join(text.lower().split())
    return re.sub(re.escape(key.lower().strip()), "{key}", text) if key.strip() else text


def main():
    ap = argparse.ArgumentParser(description="Check whether a dataset can carry a page per row.")
    ap.add_argument("csv_path")
    ap.add_argument("--key", required=True)
    ap.add_argument("--need", default="", help="columns a row must have, split by commas")
    ap.add_argument("--min-unique", type=int, default=5)
    args = ap.parse_args()
    with open(args.csv_path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        reader.fieldnames = [(f or "").strip() for f in reader.fieldnames or []]
        need = [c.strip() for c in args.need.split(",") if c.strip()]
        for c in [args.key] + need:
            if c not in reader.fieldnames:
                sys.exit("Missing column %s. Found %s" % (c, ", ".join(reader.fieldnames)))
        fields = [f for f in reader.fieldnames if f and f != args.key]
        rows = [{k: (v or "").strip() for k, v in r.items() if k} for r in reader]
    if not rows:
        sys.exit("No rows found.")

    values = {f: Counter() for f in fields}
    for r in rows:
        r["_n"] = {f: "" if r[f].lower() in EMPTY else norm(r[f], r[args.key]) for f in fields}
        for f in fields:
            if r["_n"][f]:
                values[f][r["_n"][f]] += 1
    limit = max(1, len(rows) // 10)

    print("# Dataset check")
    print()
    print("Rows %d. Fields besides %s %d." % (len(rows), args.key, len(fields)))
    print()
    print("| Field | Filled | Different values | Reading |")
    print("|---|---|---|---|")
    for f in fields:
        filled, kinds = sum(values[f].values()), len(values[f])
        if not filled:
            note = "empty"
        elif kinds == 1:
            note = "same on every page"
        elif sum(n for n in values[f].values() if n <= limit) >= 0.8 * filled:
            note = "makes pages differ"
        else:
            note = "shared by groups"
        print("| %s | %d of %d | %d | %s |" % (f, filled, len(rows), kinds, note))

    passed, failed, twins = [], Counter(), defaultdict(list)
    for r in rows:
        unique = [f for f in fields if r["_n"][f] and values[f][r["_n"][f]] <= limit]
        lacking = [f for f in need if not r["_n"][f]]
        twins[tuple(r["_n"][f] for f in fields)].append(r[args.key])
        if lacking:
            failed["lacks %s" % ", ".join(lacking)] += 1
        elif len(unique) < args.min_unique:
            failed["fewer than %d fields of its own" % args.min_unique] += 1
        else:
            passed.append((len(unique), r[args.key]))
    double = [k for k, n in Counter(r[args.key].lower() for r in rows).items() if n > 1]
    same = [v for v in twins.values() if len(v) > 1]

    print()
    print("Rows that pass the bar %d of %d (%d%%)." % (len(passed), len(rows), round(100 * len(passed) / len(rows))))
    print()
    print("| Why rows fail | Rows |")
    print("|---|---|")
    for why, n in failed.most_common():
        print("| %s | %d |" % (why, n))
    if not failed:
        print("| none | 0 |")
    print()
    if same:
        print("Groups of rows that are the same once the name is taken out %d. For example %s." % (len(same), ", ".join(same[0][:4])))
    if double:
        print("Keys listed more than once. %s." % ", ".join(double[:5]))
    if passed:
        print("First batch, richest rows first. %s." % ", ".join(k for _, k in sorted(passed, key=lambda p: (-p[0], p[1]))[:10]))
    print("Limits. The script counts fields. It cannot tell whether a field matters to a reader or whether anyone searches for the page.")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
