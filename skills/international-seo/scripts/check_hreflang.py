#!/usr/bin/env python3
"""Check a set of hreflang tags for the errors that make search engines ignore them.
Standard library only.

Usage
    python check_hreflang.py hreflang.csv

The CSV has three columns. The page that carries the tag, the hreflang value,
and the href it points to. One row per tag. Most crawlers can export this.
"""
import csv
import re
import sys
from collections import defaultdict

# Google reads a two letter language (ISO 639-1), an optional script, and an
# optional two letter region (ISO 3166-1 Alpha 2). Codes such as es-419 are not supported.
CODE = re.compile(r"^[a-z]{2}(-[a-z]{4})?(-[a-z]{2})?$", re.I)
# Values people write by habit that are not valid, with the right one.
WRONG = {
    "en-uk": "en-gb", "en-eu": "en (there is no code for Europe)",
    "es-419": "es, or one code per country (Google does not support 419)",
    "en-en": "en", "jp": "ja", "ja-jp-jp": "ja-jp", "cz": "cs", "dk": "da",
    "gr": "el", "cn": "zh-cn or zh-hans", "en-us-us": "en-us", "ua": "uk",
    "en_gb": "en-gb", "en_us": "en-us", "pt_br": "pt-br",
}
# Real codes that are often written when another one is meant.
DOUBT = {
    "uk": "Ukrainian. For the United Kingdom use en-gb", "se": "Northern Sami. For Swedish use sv",
    "si": "Sinhala. For Slovenian use sl", "kr": "Kanuri. For Korean use ko",
    "es-la": "Spanish in Laos. For Latin America use es", "zh-ch": "Chinese in Switzerland. For China use zh-cn or zh-hans",
}


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    tags = defaultdict(dict)   # page -> {code: href}
    findings = []
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as fh:
        for i, row in enumerate(csv.reader(fh), 1):
            if len(row) < 3 or not row[0].strip().lower().startswith("http"):
                continue
            page, code, href = row[0].strip(), row[1].strip().lower(), row[2].strip()
            if code in tags[page] and tags[page][code] != href:
                findings.append(("Blocker", page, "hreflang %s is used twice with different URLs" % code))
            tags[page][code] = href
            if code == "x-default":
                continue
            if code in WRONG:
                findings.append(("Blocker", page, "hreflang %s is not valid. Use %s" % (code, WRONG[code])))
            elif code in DOUBT:
                findings.append(("Minor", page, "hreflang %s means %s" % (code, DOUBT[code])))
            elif not CODE.match(code):
                findings.append(("Blocker", page, "hreflang %s is not a language code with an optional region" % code))
            if not href.startswith(("http://", "https://")):
                findings.append(("Blocker", page, "href %s for %s is not a full URL" % (href, code)))
    if not tags:
        sys.exit("No rows found. The file needs the page URL, the hreflang value and the href.")

    no_tags = defaultdict(set)
    for page, codes in tags.items():
        if page not in codes.values():
            findings.append(("Major", page, "has no tag pointing to itself"))
        if "x-default" not in codes:
            findings.append(("Minor", page, "has no x-default"))
        for code, href in codes.items():
            if href == page:
                continue
            if href not in tags:
                no_tags[href].add(code)
            elif page not in tags[href].values():
                findings.append(("Blocker", page, "points to %s (%s) but that page does not link back" % (href, code)))
    for href, codes in no_tags.items():
        findings.append(("Major", href, "is a target (%s) but carries no hreflang tags in this file, so no link is returned. Add the full set to it or crawl it" % ", ".join(sorted(codes))))
    # Every page in a set should list every version.
    valid = {c for codes in tags.values() for c in codes if c not in WRONG and (c == "x-default" or CODE.match(c))}
    for page, codes in tags.items():
        gap = sorted(valid - set(codes))
        if gap:
            findings.append(("Major", page, "does not list every version. It lacks " + ", ".join(gap)))

    order = {"Blocker": 0, "Major": 1, "Minor": 2}
    seen, unique = set(), []
    for f in sorted(findings, key=lambda f: (order[f[0]], f[1])):
        if f not in seen:
            seen.add(f)
            unique.append(f)
    print("# Hreflang check")
    print()
    print("Pages %d. Tags %d. Findings %d." % (len(tags), sum(len(c) for c in tags.values()), len(unique)))
    print()
    if unique:
        print("| Severity | Page | Finding |")
        print("|---|---|---|")
        for f in unique:
            print("| %s | %s | %s |" % f)
    else:
        print("No problems found. Every page points to itself, every link is returned and every code is valid.")
    print()
    print("Limits. This checks the tags in the file. It does not fetch the pages, so it cannot see a noindex, a redirect or a canonical that points elsewhere. Check those with a crawl.")
    return 1 if any(f[0] == "Blocker" for f in unique) else 0


if __name__ == "__main__":
    sys.exit(main())
