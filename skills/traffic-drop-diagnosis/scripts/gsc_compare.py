#!/usr/bin/env python3
"""Compare two Search Console exports and say what kind of loss each row is.
Standard library only.

Usage
    python gsc_compare.py before.csv after.csv [--brand acme,acme.com] [--top 15]

Both files are the same export (queries or pages) for two periods of the same
length. The first column is the query or the page. The files also need clicks,
impressions and position columns.

Each losing row gets one cause.
    gone          it had clicks before and has no impressions now
    rank loss     position fell by 2 or more
    demand loss   position held, impressions fell by 20 percent or more
    click loss    position and impressions held, click rate fell
"""
import argparse
import csv
import sys

NAMES = {
    "clicks": ("clicks", "url clicks"),
    "impressions": ("impressions", "impr", "impr."),
    "position": ("position", "average position", "avg position", "avg. position"),
}


def num(text):
    try:
        return float((text or "").strip().replace("%", "").replace(",", ""))
    except ValueError:
        return 0.0


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            sys.exit("%s has no header row." % path)
        key = reader.fieldnames[0]
        cols = {}
        for want, names in NAMES.items():
            for f in reader.fieldnames:
                if f.strip().lower() in names:
                    cols[want] = f
            if want not in cols:
                sys.exit("%s has no %s column. Found %s" % (path, want, ", ".join(reader.fieldnames)))
        return {r[key].strip(): {k: num(r[c]) for k, c in cols.items()} for r in reader if r[key].strip()}, key


def cause(b, a):
    if a is None or a["impressions"] == 0:
        return "gone"
    if a["position"] - b["position"] >= 2:
        return "rank loss"
    if b["impressions"] and a["impressions"] <= 0.8 * b["impressions"]:
        return "demand loss"
    return "click loss"


def main():
    ap = argparse.ArgumentParser(description="Compare two Search Console exports.")
    ap.add_argument("before")
    ap.add_argument("after")
    ap.add_argument("--brand", default="", help="brand words, comma separated, to split brand from non brand")
    ap.add_argument("--top", type=int, default=15)
    args = ap.parse_args()
    before, key = read(args.before)
    after, _ = read(args.after)
    brand = [w.strip().lower() for w in args.brand.split(",") if w.strip()]

    def total(data, field, only=None):
        return sum(v[field] for k, v in data.items() if only is None or only(k))

    cb, ca = total(before, "clicks"), total(after, "clicks")
    ib, ia = total(before, "impressions"), total(after, "impressions")
    pct = lambda new, old: ("%+.0f%%" % (100.0 * (new - old) / old)) if old else "new"
    print("# Before and after by %s" % key.lower())
    print()
    print("| Measure | Before | After | Change |")
    print("|---|---|---|---|")
    print("| Clicks | %d | %d | %s |" % (cb, ca, pct(ca, cb)))
    print("| Impressions | %d | %d | %s |" % (ib, ia, pct(ia, ib)))
    if brand:
        is_brand = lambda k: any(w in k.lower() for w in brand)
        for label, test in (("Brand clicks", is_brand), ("Non brand clicks", lambda k: not is_brand(k))):
            x, y = total(before, "clicks", test), total(after, "clicks", test)
            print("| %s | %d | %d | %s |" % (label, x, y, pct(y, x)))

    losers = []
    for k, b in before.items():
        a = after.get(k)
        lost = b["clicks"] - (a["clicks"] if a else 0)
        if lost > 0:
            losers.append((lost, k, b, a, cause(b, a)))
    losers.sort(key=lambda x: -x[0])
    lost_total = sum(l[0] for l in losers)
    gained_total = sum(a["clicks"] - before.get(k, {"clicks": 0})["clicks"] for k, a in after.items()
                       if a["clicks"] > before.get(k, {"clicks": 0})["clicks"])
    print()
    print("Rows that lost clicks %d, together %d clicks. Rows that gained, together %d clicks." % (len(losers), lost_total, gained_total))

    if losers:
        top5 = sum(l[0] for l in losers[:5])
        share = 100.0 * top5 / lost_total
        shape = "The loss is concentrated. Look at these rows first." if share >= 60 else "The loss is spread across many rows. Look for a site wide cause."
        print("The five biggest losers carry %.0f percent of the lost clicks. %s" % (share, shape))
        print()
        print("## Lost clicks by cause")
        print()
        print("| Cause | Rows | Clicks lost | Share |")
        print("|---|---|---|---|")
        by = {}
        for lost, k, b, a, c in losers:
            rows, clicks = by.get(c, (0, 0))
            by[c] = (rows + 1, clicks + lost)
        for c, (rows, clicks) in sorted(by.items(), key=lambda x: -x[1][1]):
            print("| %s | %d | %d | %.0f%% |" % (c, rows, clicks, 100.0 * clicks / lost_total))
        print()
        print("## Biggest losers")
        print()
        print("| %s | Clicks | Impressions | Position | Cause |" % key)
        print("|---|---|---|---|---|")
        for lost, k, b, a, c in losers[:args.top]:
            a = a or {"clicks": 0, "impressions": 0, "position": 0}
            print("| %s | %d to %d | %d to %d | %.1f to %s | %s |" % (
                k, b["clicks"], a["clicks"], b["impressions"], a["impressions"], b["position"],
                ("%.1f" % a["position"]) if a["impressions"] else "none", c))
    print()
    print("Limits. Two exports only. Check that both periods have the same length and the same days of the week, and compare with the same weeks last year before blaming anything but the season.")


if __name__ == "__main__":
    main()
