#!/usr/bin/env python3
"""Group keywords into pages by the results they share. Standard library only.

Usage
    python group_by_serp.py serps.csv [--top 5] [--overlap 3]

serps.csv has one row per ranking result with the columns keyword, position
and url. A volume column is optional. Two keywords go on the same page when
at least --overlap of their --top results are the same URL. Each keyword is
compared with the main keyword of a group, never with the last one added, so
a group cannot drift from its subject.
"""
import argparse
import csv
import sys
from collections import defaultdict


def clean(url):
    url = url.strip().lower().split("#")[0]
    for prefix in ("https://", "http://", "www."):
        if url.startswith(prefix):
            url = url[len(prefix):]
    return url.rstrip("/")


def main():
    ap = argparse.ArgumentParser(description="Group keywords by shared search results.")
    ap.add_argument("csv_path")
    ap.add_argument("--top", type=int, default=5, help="how many results per keyword to compare")
    ap.add_argument("--overlap", type=int, default=3, help="shared URLs needed to share a page")
    args = ap.parse_args()

    results, volume = defaultdict(dict), {}
    with open(args.csv_path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        fields = {f.strip().lower(): f for f in reader.fieldnames or []}
        for need in ("keyword", "position", "url"):
            if need not in fields:
                sys.exit("Missing column %s. Found %s" % (need, ", ".join(reader.fieldnames or [])))
        for row in reader:
            kw = row[fields["keyword"]].strip().lower()
            try:
                pos = int(float(row[fields["position"]]))
            except ValueError:
                continue
            if pos <= args.top:
                results[kw][pos] = clean(row[fields["url"]])
            if "volume" in fields and row[fields["volume"]].strip():
                try:
                    volume[kw] = int(float(row[fields["volume"]].replace(",", "")))
                except ValueError:
                    pass
    if not results:
        sys.exit("No rows found.")

    order = sorted(results, key=lambda k: (-volume.get(k, 0), k))
    groups = []  # [head, members, shared-count per member]
    for kw in order:
        urls = set(results[kw].values())
        best, best_n = None, 0
        for group in groups:
            n = len(urls & set(results[group[0]].values()))
            if n > best_n:
                best, best_n = group, n
        if best and best_n >= args.overlap:
            best[1].append((kw, best_n))
        else:
            groups.append([kw, []])

    print("# Keyword groups by shared results")
    print()
    print("Keywords %d. Groups %d. Rule. %d or more shared URLs in the top %d." % (len(results), len(groups), args.overlap, args.top))
    print()
    print("| Group | Main keyword | Volume | Also on this page | Top result |")
    print("|---|---|---|---|---|")
    for i, (head, members) in enumerate(groups, 1):
        also = ", ".join("%s (%d shared)" % m for m in members) or "none"
        top = results[head].get(1, "not in file")
        print("| G%d | %s | %s | %s | %s |" % (i, head, volume.get(head, "not counted"), also, top))
    thin = [k for k in results if len(results[k]) < args.top]
    print()
    if thin:
        print("Fewer than %d results in the file for %s. Their grouping is less sure." % (args.top, ", ".join(sorted(thin))))
    print("Limits. Shared results show that search engines treat two searches alike. Check intent and the question answered by reading the results before you merge or split.")


if __name__ == "__main__":
    main()
