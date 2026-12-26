#!/usr/bin/env python3
"""Compare business listings with the right name, address and phone.
Standard library only.

Usage
    python check_nap.py listings.csv --name "..." --address "..." --phone "..."

listings.csv has the columns source, name, address and phone, and an optional
url. A listing is wrong when the meaning differs. A difference of format only
(St or Street, brackets in a phone number) is reported apart.
"""
import argparse
import csv
import re
import sys
from collections import Counter

SHORT = {"st": "street", "rd": "road", "ave": "avenue", "av": "avenue", "blvd": "boulevard", "dr": "drive", "ln": "lane",
         "ct": "court", "sq": "square", "hwy": "highway", "pkwy": "parkway", "ste": "suite", "apt": "apartment", "&": "and",
         "n": "north", "s": "south", "e": "east", "w": "west"}
LEGAL = {"ltd", "limited", "llc", "inc", "llp", "plc", "gmbh", "co"}


def tokens(text, drop=()):
    parts = re.findall(r"[^\W_]+|&", text.lower())
    return [SHORT.get(p, p) for p in parts if p not in drop]


def digits(text):
    return re.sub(r"\D", "", text)


def same_phone(a, b):
    a, b = digits(a), digits(b)
    if not a or not b:
        return False
    return a == b or (min(len(a), len(b)) >= 9 and a[-9:] == b[-9:])


def judge(raw, right, kind):
    if not raw:
        return "missing"
    if raw == right:
        return "same"
    if kind == "phone":
        return "format" if same_phone(raw, right) else "WRONG"
    drop = LEGAL if kind == "name" else ()
    return "format" if tokens(raw, drop) == tokens(right, drop) else "WRONG"


def main():
    ap = argparse.ArgumentParser(description="Compare listings with the right details.")
    ap.add_argument("csv_path")
    ap.add_argument("--name", required=True)
    ap.add_argument("--address", required=True)
    ap.add_argument("--phone", required=True)
    args = ap.parse_args()
    right = {"name": args.name, "address": args.address, "phone": args.phone}
    with open(args.csv_path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        reader.fieldnames = [(f or "").strip().lower() for f in reader.fieldnames or []]
        for need in ("source", "name", "address", "phone"):
            if need not in reader.fieldnames:
                sys.exit("Missing column %s" % need)
        rows = [{k: (v or "").strip() for k, v in r.items() if k} for r in reader]

    results = [(r, {k: judge(r[k], right[k], k) for k in right}) for r in rows]
    wrong = [x for x in results if "WRONG" in x[1].values()]
    print("# Name, address and phone check")
    print()
    print("Listings %d. With a wrong detail %d. Fully identical %d." % (len(rows), len(wrong), sum(set(v.values()) == {"same"} for _, v in results)))
    print()
    print("| Source | Name | Address | Phone | Shown there |")
    print("|---|---|---|---|---|")
    rank = lambda x: (x[1]["phone"] != "WRONG", x[1]["address"] != "WRONG", x[1]["name"] != "WRONG", "missing" not in x[1].values())
    for r, v in sorted(results, key=rank):
        shown = "; ".join("%s: %s" % (k, r[k]) for k in ("name", "address", "phone") if v[k] == "WRONG") or "-"
        print("| %s | %s | %s | %s | %s |" % (r["source"], v["name"], v["address"], v["phone"], shown.replace("|", "/")))
    twice = [s for s, n in Counter(r["source"].lower() for r in rows).items() if n > 1]
    print()
    if twice:
        print("More than one listing on %s. Merge or remove the weaker one." % ", ".join(twice))
    print("Fix wrong phones first, then addresses, then names. Format differences can wait.")
    print("Limits. The script knows common English short forms only. Read the wrong rows before you edit a listing.")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
