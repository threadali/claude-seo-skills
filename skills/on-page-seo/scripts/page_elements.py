#!/usr/bin/env python3
"""List the on-page elements of a saved page and compare it with saved rivals.
Standard library only. Reads files and never touches the network.

Usage
    python page_elements.py page.html --query "main search"
                            [--compare rival1.html rival2.html ...]

Save each page from the browser after it has loaded, so scripts have run.
The comparison lists words that most of the rivals use in headings
or twice in the text and your page does not use at all.
"""
import argparse
import re
import sys
from collections import Counter
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "template", "svg"}
CHROME = {"nav", "header", "footer", "aside"}
VOID = {"img", "br", "hr", "meta", "link", "input", "source", "area", "base", "col", "embed", "track", "wbr"}
BLOCKS = {"p", "li", "td", "th", "div", "section", "article", "main", "br", "tr", "h1", "h2", "h3", "h4", "h5", "h6"}
STOP = set("a an and are as at be by can do for from has have how i in is it its my not of on or our so that the their "
           "them there they this to was we what when where which who why will with you your more than if but no yes all "
           "also any into about up out get one use may most other some these those then very just".split())


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.title, self.desc, self.canonical, self.robots = "", "", "", ""
        self.heads, self.text, self.links, self.images, self.types = [], [], [], [], []
        self.stack, self.head_buf, self.in_title, self.ld = [], None, False, None
        self.feed(open(path, encoding="utf-8-sig", errors="replace").read())
        self.body = " ".join("".join(self.text).split())
        self.words = re.findall(r"[^\W_]+(?:['\u2019-][^\W_]+)*", self.body)

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "meta" and a.get("name", "").lower() == "description":
            self.desc = a.get("content", "").strip()
        elif tag == "meta" and a.get("name", "").lower() == "robots":
            self.robots = a.get("content", "")
        elif tag == "link" and a.get("rel", "").lower() == "canonical":
            self.canonical = a.get("href", "")
        elif tag == "title" and "svg" not in self.stack:
            self.in_title = True
        elif tag == "img" and not CHROME & set(self.stack):
            self.images.append(a.get("alt"))
        elif tag == "a" and a.get("href") and not CHROME & set(self.stack):
            self.links.append(a["href"])
        elif tag == "script" and "ld+json" in a.get("type", ""):
            self.ld = ""
        if tag in BLOCKS:
            self.text.append(" ")
        if re.fullmatch(r"h[1-6]", tag):
            self.head_buf = (int(tag[1]), [])
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "script" and self.ld is not None:
            self.types += re.findall(r'"@type"\s*:\s*"([^"]+)"', self.ld)
            self.ld = None
        if re.fullmatch(r"h[1-6]", tag) and self.head_buf:
            self.heads.append((self.head_buf[0], " ".join("".join(self.head_buf[1]).split())))
            self.head_buf = None
        if tag in BLOCKS:
            self.text.append(" ")
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.ld is not None:
            self.ld += data
        if self.head_buf:
            self.head_buf[1].append(data)
        if not self.in_title and not (SKIP | CHROME | {"head"}) & set(self.stack):
            self.text.append(data)


def stem(word):
    return word[:-1] if len(word) > 3 and word.endswith("s") and not word.endswith("ss") else word


def tokens(text):
    return [stem(w) for w in re.findall(r"[a-z][a-z'-]+", text.lower()) if w not in STOP and len(w) > 2]


def found(query, text):
    want = [stem(w) for w in re.findall(r"\w+", query.lower()) if w not in STOP]
    have = {stem(w) for w in re.findall(r"\w+", text.lower())}
    missing = [w for w in want if w not in have]
    return "yes" if not missing else "lacks %s" % ", ".join(missing)


def cell(text):
    return text.replace("|", "\\|")


def main():
    ap = argparse.ArgumentParser(description="List on-page elements and compare with rivals.")
    ap.add_argument("page")
    ap.add_argument("--query", required=True)
    ap.add_argument("--compare", nargs="*", default=[])
    args = ap.parse_args()
    p = Page(args.page)
    title = " ".join(p.title.split())
    h1 = [t for lv, t in p.heads if lv == 1]
    opening = " ".join(p.words[:150])
    outside = [l for l in p.links if l.startswith("http")]

    print("# On-page elements for the search %r" % args.query)
    print()
    print("| Element | Found | Has the search words |")
    print("|---|---|---|")
    print("| Title | %s (%d characters) | %s |" % (cell(title) or "none", len(title), found(args.query, title)))
    print("| Meta description | %s (%d characters) | %s |" % (cell(p.desc) or "none", len(p.desc), found(args.query, p.desc)))
    print("| H1 | %s | %s |" % (cell(" / ".join(h1)) or "none", found(args.query, " ".join(h1))))
    print("| First 150 words | %s ... | %s |" % (cell(" ".join(p.words[:18])), found(args.query, opening)))
    print("| Other headings | %d | %s |" % (len(p.heads) - len(h1), found(args.query, " ".join(t for lv, t in p.heads if lv > 1))))
    print("| Canonical, robots | %s, %s | n/a |" % (p.canonical or "none", p.robots or "none"))
    print("| Words in the main text | %d | n/a |" % len(p.words))
    print("| Links in the main text | %d relative, %d full addresses | n/a |" % (len(p.links) - len(outside), len(outside)))
    print("| Images | %d, %d with no alt attribute | n/a |" % (len(p.images), sum(a is None for a in p.images)))
    print("| Structured data types | %s | n/a |" % (", ".join(dict.fromkeys(p.types)) or "none"))
    print()
    print("Heading outline")
    print()
    print("```")
    for lv, t in p.heads:
        print("%sH%d %s" % ("  " * (lv - 1), lv, t))
    print("```")

    if args.compare:
        rivals = [Page(f) for f in args.compare]
        mine, need = set(tokens(title + " " + p.body)), len(rivals) // 2 + 1
        spread, in_heads = Counter(), Counter()
        for r in rivals:
            body = Counter(tokens(r.body))
            heads = set(tokens(" ".join(t for _, t in r.heads)))
            for w in {w for w, n in body.items() if n >= 2} | heads:
                spread[w] += 1
                in_heads[w] += w in heads
        gaps = sorted((w for w, n in spread.items() if n >= need and w not in mine), key=lambda w: (-in_heads[w], -spread[w], w))
        print()
        print("| Word most rivals use and this page never does | Rivals | In their headings |")
        print("|---|---|---|")
        for w in gaps[:25]:
            print("| %s | %d of %d | %d |" % (w, spread[w], len(rivals), in_heads[w]))
        if not gaps:
            print("| none | | |")
        print()
        print("| Page | Words | Headings | Images |")
        print("|---|---|---|---|")
        for name, r in [("this page", p)] + list(zip(args.compare, rivals)):
            print("| %s | %d | %d | %d |" % (name, len(r.words), len(r.heads), len(r.images)))
    print()
    print("Limits. A missing word points at a subject to look for. Read the rival section before adding anything, and never add a word only to have it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
