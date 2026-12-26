#!/usr/bin/env python3
"""Count which domains win a set of searches. Standard library only.

Usage
    python serp_share.py results.csv [--me example.com] [--top 10] [--show 15]

results.csv has one row per result with the columns keyword, position and url.
The weighted share gives position 1 full weight, position 2 a half, position 3
a third and so on. It is a way to rank domains, not a traffic estimate.
"""
import argparse
import csv
import sys
from collections import defaultdict
from urllib.parse import urlsplit


def domain(url):
    host = urlsplit(url if "://" in url else "https://" + url).netloc.lower().split(":")[0]
    return host[4:] if host.startswith("www.") else host


def main():
    ap = argparse.ArgumentParser(description="Count which domains win a set of searches.")
    ap.add_argument("csv_path")
    ap.add_argument("--me", default="", help="your domain")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--show", type=int, default=15)
    args = ap.parse_args()
    me = domain(args.me) if args.me else ""

    best = defaultdict(dict)   # domain -> keyword -> best position
    count, rows, keywords = defaultdict(int), 0, set()
    pages = defaultdict(lambda: defaultdict(int))
    with open(args.csv_path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        reader.fieldnames = [(f or "").strip().lower() for f in reader.fieldnames or []]
        for need in ("keyword", "position", "url"):
            if need not in reader.fieldnames:
                sys.exit("Missing column %s" % need)
        for r in reader:
            try:
                pos = int(float(r["position"]))
            except (ValueError, TypeError):
                continue
            if not 1 <= pos <= args.top or not (r["url"] or "").strip():
                continue
            kw, d = r["keyword"].strip().lower(), domain(r["url"].strip())
            keywords.add(kw)
            rows += 1
            count[d] += 1
            pages[d][r["url"].strip()] += 1
            best[d][kw] = min(pos, best[d].get(kw, 99))
    if not rows:
        sys.exit("No rows found.")

    weight = {d: sum(1 / p for p in k.values()) for d, k in best.items()}
    total = sum(weight.values())
    order = sorted(best, key=lambda d: (-weight[d], d))
    print("# Who wins these searches")
    print()
    print("Searches %d. Results %d. Domains %d." % (len(keywords), rows, len(best)))
    print()
    print("| Domain | Searches present in | Results | Share of results | Weighted share | Best position | Most seen page |")
    print("|---|---|---|---|---|---|---|")
    for d in order[:args.show]:
        page = max(pages[d], key=pages[d].get)
        print("| %s%s | %d of %d | %d | %d%% | %d%% | %d | %s |" % (d, " (you)" if d == me else "", len(best[d]), len(keywords), count[d], round(100 * count[d] / rows), round(100 * weight[d] / total), min(best[d].values()), page))
    if me:
        print()
        if me not in best:
            print("%s does not appear in the top %d for any of these searches." % (me, args.top))
        print("| Search where you are absent | Who holds the top three |")
        print("|---|---|")
        for kw in sorted(keywords):
            if kw not in best.get(me, {}):
                top = sorted((k[kw], d) for d, k in best.items() if kw in k)[:3]
                print("| %s | %s |" % (kw, ", ".join("%s (%d)" % (d, p) for p, d in top)))
    few = {k for k in keywords if sum(k in v for v in best.values()) < args.top / 2}
    print()
    if few:
        print("Few results in the file for %s. Their rows count for less." % ", ".join(sorted(few)))
    print("Limits. One day, one place, one device. Subdomains are counted apart, so add up those with one owner by hand.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
