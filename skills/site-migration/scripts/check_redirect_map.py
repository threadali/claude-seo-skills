#!/usr/bin/env python3
"""Check a redirect map before a site move. Standard library only.

Usage
    python check_redirect_map.py map.csv [--live new-urls.txt] [--flat fixed-map.csv]

map.csv has two columns, the old URL then the new URL. A header row is fine.
--live  a text file with one URL per line that exists on the new site.
        Targets missing from it are reported.
--flat  write a copy of the map with every chain shortened to one hop.
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict
from urllib.parse import urlsplit


def norm(url):
    return url.strip()


def is_root(url):
    parts = urlsplit(url)
    return parts.path in ("", "/") and not parts.query


def read_map(path):
    pairs = []
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for i, row in enumerate(csv.reader(fh), 1):
            if len(row) < 2 or not row[0].strip():
                continue
            old, new = norm(row[0]), norm(row[1])
            if i == 1 and not old.lower().startswith(("http", "/")):
                continue  # header row
            pairs.append((i, old, new))
    return pairs


def main():
    ap = argparse.ArgumentParser(description="Check a redirect map before a site move.")
    ap.add_argument("map_csv")
    ap.add_argument("--live", help="file with the URLs that exist on the new site, one per line")
    ap.add_argument("--flat", help="write the map with chains shortened to one hop")
    ap.add_argument("--home-share", type=float, default=10.0,
                    help="warn when more than this percent of rows point at the home page")
    args = ap.parse_args()

    pairs = read_map(args.map_csv)
    if not pairs:
        sys.exit("No rows found. The file needs the old URL in column one and the new URL in column two.")
    findings = []  # (severity, line, message)

    targets = defaultdict(set)
    for line, old, new in pairs:
        targets[old].add(new)
    first = {}
    for line, old, new in pairs:
        if old in first:
            if len(targets[old]) > 1:
                findings.append(("Blocker", line, "%s is listed twice with different targets (first on line %d)" % (old, first[old])))
            else:
                findings.append(("Minor", line, "%s is listed twice with the same target (first on line %d)" % (old, first[old])))
        else:
            first[old] = line
    lookup = {old: new for line, old, new in pairs}

    for line, old, new in pairs:
        if not new:
            findings.append(("Blocker", line, "%s has no target" % old))
            continue
        if old == new:
            findings.append(("Blocker", line, "%s redirects to itself" % old))
            continue
        if old.rstrip("/") == new.rstrip("/"):
            findings.append(("Minor", line, "%s differs from its target only by the trailing slash. Check this is intended" % old))
        if new.startswith("http://"):
            findings.append(("Major", line, "target %s is not HTTPS" % new))
        if urlsplit(new).path != urlsplit(new).path.lower():
            findings.append(("Minor", line, "target %s has capital letters in the path" % new))

    # Chains and loops.
    flat = {}
    looped = set()
    for line, old, new in pairs:
        seen, cur, hops = [old], new, 1
        while cur in lookup and cur not in seen:
            seen.append(cur)
            cur = lookup[cur]
            hops += 1
        if cur in seen:
            findings.append(("Blocker", line, "loop. " + " > ".join(seen + [cur])))
            flat[old] = new
            looped.add(old)
        else:
            if hops > 1:
                findings.append(("Major", line, "chain of %d hops. %s. Point %s straight at %s" % (hops, " > ".join(seen + [cur]), old, cur)))
            flat[old] = cur

    # Too many pages sent to the home page reads as a soft 404.
    home = [old for line, old, new in pairs if new and is_root(new) and not is_root(old)]
    share = 100.0 * len(home) / len(pairs)
    if share > args.home_share:
        findings.append(("Major", 0, "%d of %d rows (%.0f percent) point at the home page. Give each a closer match or let it return 404 or 410" % (len(home), len(pairs), share)))

    # Targets that do not exist on the new site.
    if args.live:
        with open(args.live, encoding="utf-8-sig") as fh:
            live = {norm(u) for u in fh if u.strip()}
        for line, old, new in pairs:
            final = flat.get(old, new)
            if final and old not in looped and final not in live:
                findings.append(("Blocker", line, "target %s is not in the list of live new URLs" % final))

    order = {"Blocker": 0, "Major": 1, "Minor": 2}
    findings.sort(key=lambda f: (order[f[0]], f[1]))
    counts = Counter(f[0] for f in findings)
    print("# Redirect map check")
    print()
    print("Rows %d. Blockers %d. Major %d. Minor %d." % (len(pairs), counts["Blocker"], counts["Major"], counts["Minor"]))
    print()
    if findings:
        print("| Severity | Line | Finding |")
        print("|---|---|---|")
        for severity, line, message in findings:
            print("| %s | %s | %s |" % (severity, line or "all", message))
    else:
        print("No problems found in the map itself.")
    print()
    if not args.live:
        print("Not checked. Whether each target exists on the new site. Pass --live with the new URL list.")
    print("Limits. This checks the file, not the server. Test the live redirects after launch.")

    if args.flat:
        with open(args.flat, "w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh)
            writer.writerow(["old_url", "new_url"])
            done = set()
            for line, old, new in pairs:
                if old not in done:
                    writer.writerow([old, flat.get(old, new)])
                    done.add(old)
        print("Wrote %s with %d rows, chains shortened to one hop." % (args.flat, len(done)))
    return 1 if counts["Blocker"] else 0


if __name__ == "__main__":
    sys.exit(main())
