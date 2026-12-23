#!/usr/bin/env python3
"""Read an internal link export and report orphans, deep pages, weak pages and
anchor problems. Standard library only.

Usage
    python link_graph.py links.csv --home https://example.com/ [--pages pages.txt]

links.csv has the columns source, target and anchor, one row per link. Most
crawlers export this as "all inlinks" or "internal links".
--pages  a text file with every URL that should be reachable, one per line
         (the sitemap is a good source). Without it only linked pages are known,
         so true orphans cannot be found.
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict, deque

GENERIC = {"click here", "read more", "here", "learn more", "more", "this page", "link", "this", "see more", "find out more"}


def norm(url):
    return url.strip().split("#")[0]


def main():
    ap = argparse.ArgumentParser(description="Report internal link problems from a crawl export.")
    ap.add_argument("links_csv")
    ap.add_argument("--home", required=True, help="the home page URL, where click depth starts")
    ap.add_argument("--pages", help="file with every URL that should be reachable")
    ap.add_argument("--max-depth", type=int, default=3)
    ap.add_argument("--min-inlinks", type=int, default=2)
    args = ap.parse_args()

    out, inl, anchors = defaultdict(set), defaultdict(set), defaultdict(Counter)
    with open(args.links_csv, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        fields = {f.strip().lower(): f for f in reader.fieldnames or []}
        for need in ("source", "target"):
            if need not in fields:
                sys.exit("Missing column %s. Found %s" % (need, ", ".join(reader.fieldnames or [])))
        for row in reader:
            s, t = norm(row[fields["source"]]), norm(row[fields["target"]])
            if not s or not t or s == t:
                continue
            out[s].add(t)
            inl[t].add(s)
            if "anchor" in fields:
                anchors[t][row[fields["anchor"]].strip().lower() or "(empty)"] += 1
    pages = set(out) | set(inl)
    listed = set()
    if args.pages:
        with open(args.pages, encoding="utf-8-sig") as fh:
            listed = {norm(u) for u in fh if u.strip()}
        pages |= listed
    home = norm(args.home)

    depth, queue = {home: 0}, deque([home])
    while queue:
        cur = queue.popleft()
        for nxt in out.get(cur, ()):
            if nxt not in depth:
                depth[nxt] = depth[cur] + 1
                queue.append(nxt)

    print("# Internal link report")
    print()
    print("Pages %d. Links %d. Home %s." % (len(pages), sum(len(v) for v in out.values()), home))

    print()
    print("## Orphans and unreachable pages")
    print()
    orphans = sorted(p for p in pages if p != home and not inl.get(p))
    unreachable = sorted(p for p in pages if p not in depth and inl.get(p))
    if not args.pages:
        print("Not fully checked. Pass --pages with the sitemap URLs to find pages no link points to.")
    if orphans or unreachable:
        print("| Page | Problem |")
        print("|---|---|")
        for p in orphans:
            print("| %s | no internal link points to it |" % p)
        for p in unreachable:
            print("| %s | linked, but no path leads to it from the home page |" % p)
    elif args.pages:
        print("None. Every listed page has at least one link and a path from the home page.")

    print()
    print("## Pages deeper than %d clicks" % args.max_depth)
    print()
    deep = sorted((d, p) for p, d in depth.items() if d > args.max_depth)
    if deep:
        print("| Page | Clicks from home |")
        print("|---|---|")
        for d, p in deep:
            print("| %s | %d |" % (p, d))
    else:
        print("None.")

    print()
    print("## Pages with fewer than %d linking pages" % args.min_inlinks)
    print()
    weak = sorted((len(inl[p]), p) for p in pages if p != home and 0 < len(inl.get(p, ())) < args.min_inlinks)
    if weak:
        print("| Page | Linking pages | Linked from |")
        print("|---|---|---|")
        for n, p in weak:
            print("| %s | %d | %s |" % (p, n, ", ".join(sorted(inl[p]))))
    else:
        print("None.")

    print()
    print("## Anchor text problems")
    print()
    rows = []
    for target, counter in sorted(anchors.items()):
        generic = sorted(a for a in counter if a in GENERIC or a == "(empty)")
        if generic:
            rows.append((target, "generic or empty anchor", ", ".join("%s x%d" % (a, counter[a]) for a in generic)))
    by_anchor = defaultdict(set)
    for target, counter in anchors.items():
        for a in counter:
            if a not in GENERIC and a != "(empty)":
                by_anchor[a].add(target)
    for a, targets in sorted(by_anchor.items()):
        if len(targets) > 1:
            rows.append((", ".join(sorted(targets)), "one anchor used for several pages", a))
    if rows:
        print("| Target | Problem | Anchor |")
        print("|---|---|---|")
        for r in rows:
            print("| %s | %s | %s |" % r)
    else:
        print("None found." if anchors else "Not checked. The export has no anchor column.")

    print()
    print("## Most linked pages")
    print()
    print("| Page | Linking pages |")
    print("|---|---|")
    for p, n in sorted(((p, len(s)) for p, s in inl.items()), key=lambda x: (-x[1], x[0]))[:10]:
        print("| %s | %d |" % (p, n))
    print()
    print("Limits. This counts links in the export. It cannot tell a link in the main text from one in the menu or footer unless the export was filtered first.")


if __name__ == "__main__":
    main()
