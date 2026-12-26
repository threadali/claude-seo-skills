#!/usr/bin/env python3
"""Sort a backlink export into anchor types by referring domain.
Standard library only.

Usage
    python anchor_mix.py backlinks.csv --brand "Acme,Acme Books" --domain acme.example
                         --keywords "accounting software,bookkeeping app"

backlinks.csv needs a source URL column (source, referring page url, source url)
and an anchor column (anchor, anchor text). A target column and a rel or type
column are used when present. Each domain counts once per anchor, so a sitewide
link does not count a thousand times.
"""
import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from urllib.parse import urlsplit

NAMES = {
    "source": ("source", "source url", "referring page url", "from", "url from"),
    "anchor": ("anchor", "anchor text", "text"),
    "target": ("target", "target url", "to", "url to"),
    "rel": ("rel", "type", "link type", "nofollow"),
}
GENERIC = {"click here", "here", "this", "website", "site", "link", "read more", "more", "source", "visit", "this article",
           "this site", "learn more", "visit website", "homepage", "home page", "this guide", "this page", "article"}
RANGES = [("brand", "30 to 50"), ("plain url", "10 to 20"), ("generic", "10 to 20"), ("partial match", "10 to 15"),
          ("exact match", "5 or less"), ("other words", "no range"), ("image or empty", "no range")]


def norm(text):
    return " ".join(re.findall(r"[^\W_]+", text.lower()))


def main():
    ap = argparse.ArgumentParser(description="Sort backlinks into anchor types.")
    ap.add_argument("csv_path")
    ap.add_argument("--brand", required=True, help="brand names, split by commas")
    ap.add_argument("--domain", required=True)
    ap.add_argument("--keywords", default="", help="money phrases, split by commas")
    args = ap.parse_args()
    brands = [norm(b) for b in args.brand.split(",") if b.strip()]
    keys = [norm(k) for k in args.keywords.split(",") if k.strip()]
    own = args.domain.lower().replace("www.", "")

    def kind(anchor):
        low, n = anchor.lower().strip(), norm(anchor)
        if not n:
            return "image or empty"
        if own in low or re.match(r"(https?://|www\.)", low):
            return "plain url"
        if n in keys:
            return "exact match"
        if any(re.search(r"\b%s\b" % re.escape(b), n) for b in brands):
            return "brand"
        if n in GENERIC:
            return "generic"
        if any(k in n or len(set(k.split()) & set(n.split())) >= 2 for k in keys):
            return "partial match"
        return "other words"

    with open(args.csv_path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        have = {(f or "").strip().lower(): f for f in reader.fieldnames or []}
        col = {k: next((have[a] for a in al if a in have), None) for k, al in NAMES.items()}
        if not col["source"] or not col["anchor"]:
            sys.exit("Need a source column and an anchor column. Found %s" % ", ".join(have))
        pairs, links, rels, targets = {}, Counter(), Counter(), defaultdict(set)
        for r in reader:
            src = (r[col["source"]] or "").strip()
            host = urlsplit(src if "://" in src else "https://" + src).netloc.lower().replace("www.", "")
            if not host or host == own:
                continue
            anchor = (r[col["anchor"]] or "").strip()
            links[host] += 1
            pairs[(host, norm(anchor) or "(empty)")] = anchor
            if col["target"]:
                targets[(r[col["target"]] or "").strip()].add(host)
            if col["rel"]:
                rels[(r[col["rel"]] or "followed").strip().lower() or "followed"] += 1
    if not pairs:
        sys.exit("No rows found.")

    kinds = Counter(kind(a) for a in pairs.values())
    total, domains = sum(kinds.values()), len(links)
    print("# Anchor mix")
    print()
    print("Links %d. Referring domains %d. Domain and anchor pairs %d." % (sum(links.values()), domains, total))
    print()
    print("| Anchor type | Pairs | Share | Starting range, percent |")
    print("|---|---|---|---|")
    for k, rng in RANGES:
        print("| %s | %d | %d%% | %s |" % (k, kinds[k], round(100 * kinds[k] / total), rng))
    phrase, shown = defaultdict(set), {}
    for (host, n), a in pairs.items():
        phrase[n].add(host)
        shown.setdefault(n, a)
    print()
    print("| Most used anchors | Type | Domains | Share of domains |")
    print("|---|---|---|---|")
    warn = []
    for n, hosts in sorted(phrase.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:10]:
        share, k = 100 * len(hosts) / domains, kind(shown[n])
        print("| %s | %s | %d | %d%% |" % (shown[n].replace("|", "/") or "(empty)", k, len(hosts), round(share)))
        if share > 20 and k in ("exact match", "partial match"):
            warn.append("%r comes from %d%% of domains. Ask new sites for the brand or a natural phrase" % (n, round(share)))
    if targets:
        print()
        print("| Linked page | Domains |")
        print("|---|---|")
        for t, hosts in sorted(targets.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:10]:
            print("| %s | %d |" % (t or "not given", len(hosts)))
    if rels:
        print()
        print("Link attributes. %s." % ", ".join("%s %d" % kv for kv in rels.most_common()))
    many = [h for h, n in links.items() if n >= 20]
    if many:
        warn.append("20 or more links each from %s. Probably sitewide. Look at one page of each" % ", ".join(sorted(many)))
    if kinds["exact match"] / total > 0.05 and total >= 20:
        warn.append("exact match anchors are over 5 percent")
    print()
    for w in warn:
        print("Look at this. %s." % w)
    if total < 20:
        print("Under 20 pairs, so shares mean little. Read the list instead.")
    print("Limits. The ranges are starting values from common practice, not limits set by a search engine. A tool sees part of the web only.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
