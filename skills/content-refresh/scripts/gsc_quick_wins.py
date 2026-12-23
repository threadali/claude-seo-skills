#!/usr/bin/env python3
"""Find refresh candidates in a Search Console export. Standard library only.

Usage
    python gsc_quick_wins.py export.csv [--min-impr 100] [--low-ctr 2.0] [--top 15]

The CSV needs a query column and clicks, impressions and position columns.
A page column is optional and switches on the cannibalisation check.
Header names from the Search Console screen export, the API and Looker Studio
are all accepted (Top queries, Query, Top pages, Page, Landing page, CTR, Position).
"""
import argparse
import csv
import sys
from collections import defaultdict

ALIASES = {
    "query": ("query", "top queries", "queries", "search query", "keyword"),
    "page": ("page", "top pages", "pages", "landing page", "url", "address"),
    "clicks": ("clicks", "url clicks"),
    "impressions": ("impressions", "impr", "impr."),
    "ctr": ("ctr", "url ctr", "site ctr"),
    "position": ("position", "average position", "avg position", "avg. position"),
}


def num(text):
    text = (text or "").strip().replace("%", "").replace(",", "")
    try:
        return float(text)
    except ValueError:
        return 0.0


def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            sys.exit("The file has no header row.")
        cols = {}
        for want, names in ALIASES.items():
            for field in reader.fieldnames:
                if field.strip().lower() in names:
                    cols[want] = field
                    break
        missing = [c for c in ("query", "clicks", "impressions", "position") if c not in cols]
        if missing:
            sys.exit("Missing columns " + ", ".join(missing) + ". Found " + ", ".join(reader.fieldnames))
        rows = []
        for raw in reader:
            impressions = num(raw[cols["impressions"]])
            clicks = num(raw[cols["clicks"]])
            rows.append({
                "query": raw[cols["query"]].strip(),
                "page": raw[cols["page"]].strip() if "page" in cols else "",
                "clicks": clicks,
                "impressions": impressions,
                "ctr": 100.0 * clicks / impressions if impressions else 0.0,
                "position": num(raw[cols["position"]]),
            })
        return rows, "page" in cols


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    for row in rows:
        out.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Find refresh candidates in a Search Console export.")
    ap.add_argument("csv_path")
    ap.add_argument("--min-impr", type=float, default=100, help="ignore rows under this many impressions")
    ap.add_argument("--low-ctr", type=float, default=2.0, help="CTR percent that counts as low in positions 1 to 5")
    ap.add_argument("--top", type=int, default=15, help="rows to print per list")
    args = ap.parse_args()

    rows, has_page = read_rows(args.csv_path)
    big = [r for r in rows if r["impressions"] >= args.min_impr]
    print("# Search Console quick wins")
    print()
    print("Rows read %d. Rows with at least %d impressions %d." % (len(rows), args.min_impr, len(big)))

    # 1. Striking distance. Positions 4 to 20 with real demand.
    near = sorted((r for r in big if 4 <= r["position"] <= 20), key=lambda r: -r["impressions"])
    print()
    print("## Striking distance (positions 4 to 20)")
    print()
    if near:
        print(table(["Query", "Page", "Impressions", "Clicks", "Position"],
                    [(r["query"], r["page"] or "not in export", int(r["impressions"]), int(r["clicks"]),
                      "%.1f" % r["position"]) for r in near[:args.top]]))
    else:
        print("None found.")

    # 2. Ranks well but few people click. Title and meta description work.
    low = sorted((r for r in big if 0 < r["position"] <= 5 and r["ctr"] < args.low_ctr),
                 key=lambda r: -r["impressions"])
    print()
    print("## High position, low click rate (positions 1 to 5, CTR under %.1f percent)" % args.low_ctr)
    print()
    if low:
        print(table(["Query", "Page", "Impressions", "CTR %", "Position"],
                    [(r["query"], r["page"] or "not in export", int(r["impressions"]), "%.2f" % r["ctr"],
                      "%.1f" % r["position"]) for r in low[:args.top]]))
    else:
        print("None found.")

    # 3. Cannibalisation. One query split over two or more pages.
    print()
    print("## One query, several pages")
    print()
    if not has_page:
        print("Not checked. The export has no page column. Export query and page together to run this check.")
    else:
        by_query = defaultdict(list)
        for r in rows:
            by_query[r["query"]].append(r)
        hits = []
        for query, group in by_query.items():
            total = sum(r["impressions"] for r in group)
            if total < args.min_impr:
                continue
            real = [r for r in group if r["impressions"] >= 0.1 * total]
            if len(real) >= 2:
                real.sort(key=lambda r: -r["impressions"])
                hits.append((total, query, real))
        hits.sort(key=lambda h: -h[0])
        if hits:
            out = []
            for total, query, real in hits[:args.top]:
                pages = "<br>".join("%s (%d impressions, position %.1f)" % (r["page"], r["impressions"], r["position"])
                                    for r in real)
                out.append((query, int(total), pages))
            print(table(["Query", "Impressions", "Pages sharing it"], out))
        else:
            print("None found.")
    print()
    print("Limits. This reads one export. It does not know the date range, the country or the device split.")


if __name__ == "__main__":
    main()
