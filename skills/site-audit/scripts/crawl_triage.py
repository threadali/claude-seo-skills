#!/usr/bin/env python3
"""Turn a crawl export into counts for a site audit. Standard library only.

Usage
    python crawl_triage.py crawl.csv [--sitemap urls.txt] [--money money.txt]
                           [--thin 300] [--depth 3]

crawl.csv is an export with one row per URL. Common column names are
understood. A check whose column is missing is listed as skipped. The sitemap
and money files hold one URL per line. A sitemap XML file works too.
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from urllib.parse import urljoin, urlsplit, urlunsplit

COLUMNS = {
    "url": ("address", "url", "page", "loc"),
    "status": ("status code", "status", "http status code"),
    "indexability": ("indexability", "indexable"),
    "robots": ("meta robots 1", "meta robots", "robots"),
    "title": ("title 1", "title", "page title"),
    "description": ("meta description 1", "meta description", "description"),
    "h1": ("h1-1", "h1", "h1 1"),
    "words": ("word count", "words"),
    "canonical": ("canonical link element 1", "canonical", "canonical url"),
    "inlinks": ("unique inlinks", "inlinks", "internal links in"),
    "depth": ("crawl depth", "depth", "click depth"),
}


def norm(url):
    """Lower case the host and drop the fragment. The path stays as it is."""
    p = urlsplit(url.strip())
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path or "/", p.query, ""))


def number(text):
    try:
        return int(float(text.replace(",", "")))
    except (ValueError, AttributeError):
        return None


def read_urls(path):
    text = open(path, encoding="utf-8-sig").read()
    found = re.findall(r"<loc>\s*(.*?)\s*</loc>", text, re.S) or text.split()
    return list(dict.fromkeys(norm(u.replace("&amp;", "&")) for u in found if "://" in u))


def main():
    ap = argparse.ArgumentParser(description="Count crawl problems for a site audit.")
    ap.add_argument("crawl")
    ap.add_argument("--sitemap", help="sitemap URLs, one per line, or a sitemap XML file")
    ap.add_argument("--money", help="money page URLs, one per line")
    ap.add_argument("--thin", type=int, default=300, help="flag indexable pages under this many words")
    ap.add_argument("--depth", type=int, default=3, help="deepest ideal click depth")
    args = ap.parse_args()

    with open(args.crawl, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        names = {(f or "").strip().lower(): f for f in reader.fieldnames or []}
        col = {k: next((names[a] for a in al if a in names), None) for k, al in COLUMNS.items()}
        if not col["url"] or not col["status"]:
            sys.exit("The crawl file needs a URL column and a status column. Found %s" % ", ".join(names))
        pages = {}
        for row in reader:
            if (row[col["url"]] or "").strip():
                pages[norm(row[col["url"]])] = {k: (row[c] or "").strip() if c else "" for k, c in col.items()}

    def indexable(u):
        p = pages[u]
        if p["status"] != "200" or "noindex" in p["robots"].lower():
            return False
        if p["indexability"].lower() in ("non-indexable", "no", "false", "0"):
            return False
        return not p["canonical"] or norm(urljoin(u, p["canonical"])) == u

    live = [u for u in pages if indexable(u)]
    rows, skipped = [], []

    def add(layer, name, urls, base):
        rows.append((layer, name, list(urls), base))

    def need(name, *keys):
        missing = [k for k in keys if not col[k]]
        if missing:
            skipped.append("%s (no %s column)" % (name, " or ".join(missing)))
        return not missing

    add("2 Crawl and index", "Returns 4xx or 5xx", [u for u in pages if pages[u]["status"][:1] in "45" and pages[u]["status"]], len(pages))
    add("2 Crawl and index", "Redirects found by the crawl", [u for u in pages if pages[u]["status"][:1] == "3"], len(pages))
    if need("Canonical checks", "canonical"):
        bad = []
        for u in pages:
            target = pages[u]["canonical"] and norm(urljoin(u, pages[u]["canonical"]))
            if target and target != u and target in pages and pages[target]["status"] != "200":
                bad.append(u)
        add("2 Crawl and index", "Canonical points to a URL that is not 200", bad, len(pages))
        add("2 Crawl and index", "Returns 200 with no canonical", [u for u in pages if pages[u]["status"] == "200" and not pages[u]["canonical"]], len(pages))
        add("2 Crawl and index", "noindex and canonical to another URL", [u for u in pages if "noindex" in pages[u]["robots"].lower() and pages[u]["canonical"] and norm(urljoin(u, pages[u]["canonical"])) != u], len(pages))
    if need("Links in", "inlinks"):
        add("1 Architecture", "Indexable with one internal link or none", [u for u in live if (number(pages[u]["inlinks"]) or 0) <= 1], len(live))
    if need("Click depth", "depth"):
        add("1 Architecture", "Indexable and deeper than %d clicks" % args.depth, [u for u in live if (number(pages[u]["depth"]) or 0) > args.depth], len(live))
    for key, label in (("title", "title"), ("description", "meta description"), ("h1", "H1")):
        if need("Missing or repeated %s" % label, key):
            add("3 On-page", "No %s" % label, [u for u in live if not pages[u][key]], len(live))
            same = defaultdict(list)
            for u in live:
                if pages[u][key]:
                    same[pages[u][key].lower()].append(u)
            add("3 On-page", "Same %s as another page" % label, [u for g in same.values() if len(g) > 1 for u in g], len(live))
    if need("Thin pages", "words"):
        add("3 On-page", "Indexable and under %d words" % args.thin, [u for u in live if number(pages[u]["words"]) is not None and number(pages[u]["words"]) < args.thin], len(live))
    if args.sitemap:
        listed = read_urls(args.sitemap)
        add("2 Crawl and index", "In the sitemap but not indexable", [u for u in listed if u in pages and not indexable(u)], len(listed))
        add("1 Architecture", "In the sitemap, not reached by the crawl", [u for u in listed if u not in pages], len(listed))
        add("2 Crawl and index", "Indexable, not in the sitemap", [u for u in live if u not in listed], len(live))
    else:
        skipped.append("Sitemap comparison (no --sitemap file)")

    print("# Crawl triage")
    print()
    print("URLs %d. Indexable %d. Not indexable %d." % (len(pages), len(live), len(pages) - len(live)))
    print()
    print("| Layer | Check | URLs | Of | Share | Examples |")
    print("|---|---|---|---|---|---|")
    for layer, name, urls, base in sorted(rows, key=lambda r: (r[0], -len(r[2]))):
        share = "%d%%" % round(100 * len(urls) / base) if base else "n/a"
        print("| %s | %s | %d | %d | %s | %s |" % (layer, name, len(urls), base, share, ", ".join(urls[:3]) or "none"))

    blockers = 0
    if args.money:
        print()
        print("| Money page | Status | Indexable | Links in | Depth | Words | Verdict |")
        print("|---|---|---|---|---|---|---|")
        for u in read_urls(args.money):
            if u not in pages:
                print("| %s | not crawled | unknown | 0 | unknown | unknown | Blocker. No link leads to it |" % u)
                blockers += 1
                continue
            p, faults = pages[u], []
            if not indexable(u):
                faults.append("Blocker. Cannot be indexed as it is")
                blockers += 1
            if col["inlinks"] and not number(p["inlinks"]):
                faults.append("Blocker. No internal links")
                blockers += 1
            if (number(p["depth"]) or 0) > args.depth:
                faults.append("Major. Too deep")
            print("| %s | %s | %s | %s | %s | %s | %s |" % (u, p["status"], "yes" if indexable(u) else "no", p["inlinks"] or "not in file", p["depth"] or "not in file", p["words"] or "not in file", ". ".join(faults) or "ok"))
    else:
        skipped.append("Money page check (no --money file)")
    print()
    for s in skipped:
        print("skipped: %s" % s)
    print("Limits. Counts point at pages to read. Word count alone does not make a page thin, and one shared title can be right on paginated lists.")
    return 1 if blockers else 0


if __name__ == "__main__":
    sys.exit(main())
