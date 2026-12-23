#!/usr/bin/env python3
"""Check the JSON-LD in a saved HTML page or a .json file. Standard library only.

Usage
    python check_jsonld.py page.html
    python check_jsonld.py markup.json

It finds every JSON-LD block, lists the types, and reports syntax errors,
missing properties, @id references that point nowhere, and values in the wrong
format. The property lists are a starting set for common types. Rich result
rules change, so confirm against the search engine's own documentation.
"""
import json
import re
import sys

# type -> (properties a page needs, properties worth adding)
RULES = {
    "Organization": (["name", "url"], ["logo", "sameAs"]),
    "WebSite": (["name", "url"], ["publisher"]),
    "WebPage": (["name", "url"], ["isPartOf"]),
    "Article": (["headline", "author", "datePublished"], ["image", "dateModified", "publisher"]),
    "BlogPosting": (["headline", "author", "datePublished"], ["image", "dateModified", "publisher"]),
    "NewsArticle": (["headline", "author", "datePublished"], ["image", "dateModified", "publisher"]),
    "Product": (["name", "image"], ["description", "sku", "brand", "offers"]),
    "Offer": (["price", "priceCurrency"], ["availability", "url"]),
    "AggregateRating": (["ratingValue"], ["reviewCount", "ratingCount"]),
    "Review": (["author", "reviewRating"], ["datePublished"]),
    "BreadcrumbList": (["itemListElement"], []),
    "LocalBusiness": (["name", "address"], ["telephone", "openingHoursSpecification", "geo", "url"]),
    "FAQPage": (["mainEntity"], []),
    "Question": (["name", "acceptedAnswer"], []),
    "Event": (["name", "startDate", "location"], ["endDate", "offers", "image"]),
    "VideoObject": (["name", "thumbnailUrl", "uploadDate"], ["description", "duration", "contentUrl"]),
    "Person": (["name"], ["url", "sameAs", "jobTitle"]),
}
DATE_KEYS = ("datePublished", "dateModified", "startDate", "endDate", "uploadDate")
URL_KEYS = ("url", "logo", "image", "thumbnailUrl", "contentUrl")
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2})?(\.\d+)?(Z|[+-]\d{2}:?\d{2})?)?$")
BLOCK = re.compile(r"<script[^>]*type\s*=\s*[\"']application/ld\+json[\"'][^>]*>(.*?)</script>", re.I | re.S)


def blocks_from(path):
    text = open(path, encoding="utf-8-sig").read()
    if path.lower().endswith(".json") or text.lstrip().startswith(("{", "[")):
        return [text]
    return BLOCK.findall(text)


def walk(node, found, refs):
    """Collect every typed node and every bare {"@id": ...} reference."""
    if isinstance(node, list):
        for item in node:
            walk(item, found, refs)
    elif isinstance(node, dict):
        if "@graph" in node:
            walk(node["@graph"], found, refs)
        if "@type" in node:
            found.append(node)
        elif set(node) == {"@id"}:
            refs.append(node["@id"])
        for key, value in node.items():
            if key != "@graph":
                walk(value, found, refs)


def types_of(node):
    t = node.get("@type")
    return t if isinstance(t, list) else [t]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    blocks = blocks_from(sys.argv[1])
    print("# JSON-LD check")
    print()
    if not blocks:
        print("No JSON-LD found in the file. If the site adds it with scripts, save the rendered page and run again.")
        return 1
    findings, nodes, refs = [], [], []
    for i, raw in enumerate(blocks, 1):
        try:
            walk(json.loads(raw.strip()), nodes, refs)
        except json.JSONDecodeError as err:
            findings.append(("Blocker", "block %d" % i, "does not parse. %s at line %d. The whole block is ignored by search engines" % (err.msg, err.lineno)))
    ids = [n["@id"] for n in nodes if "@id" in n]
    print("Blocks %d. Typed nodes %d." % (len(blocks), len(nodes)))
    print()
    print("| Type | @id | Properties |")
    print("|---|---|---|")
    for n in nodes:
        print("| %s | %s | %s |" % (", ".join(str(t) for t in types_of(n)), n.get("@id", "none"),
                                  ", ".join(k for k in n if not k.startswith("@"))))
    for n in nodes:
        label = ("%s %s" % ("/".join(str(t) for t in types_of(n)), n.get("@id", ""))).strip()
        for t in types_of(n):
            need, nice = RULES.get(t, ([], []))
            for key in need:
                if n.get(key) in (None, "", [], {}):
                    findings.append(("Major", label, "missing %s" % key))
            lacking = [k for k in nice if k not in n]
            if lacking:
                findings.append(("Minor", label, "worth adding " + ", ".join(lacking)))
        for key in DATE_KEYS:
            if isinstance(n.get(key), str) and not ISO_DATE.match(n[key]):
                findings.append(("Major", label, "%s is %r, not an ISO 8601 date such as 2026-01-31" % (key, n[key])))
        for key in URL_KEYS:
            if isinstance(n.get(key), str) and not n[key].startswith(("http://", "https://")):
                findings.append(("Major", label, "%s is %r, not a full URL" % (key, n[key])))
        if "Offer" in types_of(n):
            price = str(n.get("price", ""))
            if price and not re.match(r"^\d+(\.\d+)?$", price):
                findings.append(("Major", label, "price is %r. Use digits and a dot only, with the currency in priceCurrency" % price))
            cur = str(n.get("priceCurrency", ""))
            if cur and not re.match(r"^[A-Z]{3}$", cur):
                findings.append(("Major", label, "priceCurrency is %r, not an upper case three letter code such as USD" % cur))
            avail = str(n.get("availability", ""))
            if avail and "schema.org/" not in avail:
                findings.append(("Minor", label, "availability is %r. Use the full form such as https://schema.org/InStock" % avail))
    for ref in sorted(set(refs)):
        if ref not in ids:
            findings.append(("Major", ref, "is referenced by @id but no node on the page has that @id"))
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        findings.append(("Major", dup, "the same @id is used by %d nodes" % ids.count(dup)))
    print()
    order = {"Blocker": 0, "Major": 1, "Minor": 2}
    findings.sort(key=lambda f: order[f[0]])
    if findings:
        print("| Severity | Node | Finding |")
        print("|---|---|---|")
        for f in findings:
            print("| %s | %s | %s |" % f)
    else:
        print("No problems found by this check.")
    print()
    print("Limits. This checks syntax and a starting list of properties. It cannot see whether the markup matches the visible page. Check that by eye, then run a rich result test.")
    return 1 if any(f[0] == "Blocker" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
